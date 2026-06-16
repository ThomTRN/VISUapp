using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace VISUApp
{
    public partial class GraphPopUp : Form
    {
        string id = "NAN";
        int[] years;
        string[] cities;
        string[] departments;

        private readonly string cmdStr;
        private string tempFolder;
        private string pythonPath;
        private string fileName;

        public GraphPopUp(string id)
        {
            InitializeComponent();
            this.id = id;
            cmdStr = "cmd.exe";
            pythonPath = "";
            tempFolder = @"C:/Temp/";
            Start();
        }

        public void Start()
        {
            perimeterComboBox.SelectedIndex = 0;
            labelTest.Text = id;
            SetupValues();
            pythonLaunch();
        }

        public void SetupValues()
        {
            string exeDirectory = AppDomain.CurrentDomain.BaseDirectory;
            DirectoryInfo di = new DirectoryInfo(exeDirectory);

            while (di != null && !Directory.Exists(Path.Combine(di.FullName, "Python-files")))
            {
                di = di.Parent;
            }

            if (di == null)
            {
                MessageBox.Show("Impossible de trouver le dossier 'Python-files'. Vérifiez l'arborescence.", "Erreur", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return;
            }

            string pythonFolder = Path.Combine(di.FullName, "Python-files");
            pythonFolder = @pythonFolder;

            switch (id)
            {
                case "id1":
                    yearMaxUpDown.Maximum = 2025;
                    fileName = "Graph-Radar.png";
                    string scriptPath1 = Path.Combine(pythonFolder, "radar_chart_air.py");
                    pythonPath = $"\"{scriptPath1}\" \"Frédéric*Chopin\""; //the '*' split the name so if a name contains a ' ' or '-' it could be easier to split correctly
                    break;
                case "id2":
                    yearMaxUpDown.Maximum = 1967;
                    fileName = "Graph-Radar.png";
                    string scriptPath2 = Path.Combine(pythonFolder, "radar_chart_air.py");
                    pythonPath = $"\"{scriptPath2}\" \"Antonio*Vivaldi\" \"Frédéric*Chopin\"";
                    break;
                default:
                    break;
            }
        }

        private void SaveImage()
        {
            SaveFileDialog saveFileDialog = new SaveFileDialog();
            saveFileDialog.Filter = "Images | *.png; *.jpg|Tous les fichiers. (*.*)|*.*";
            saveFileDialog.DefaultExt = "png";
            saveFileDialog.Title = "Sauvegarder le graphique.";
            saveFileDialog.FileName = "graph";

            if (saveFileDialog.ShowDialog() == DialogResult.OK)
            {
                graphPictureBox.Image.Save(saveFileDialog.FileName);
            }
        }

        private void perimeterComboBox_SelectedIndexChanged(object sender, EventArgs e)
        {
            if (perimeterComboBox.SelectedIndex == 0)
            {
                positionTextBox.Enabled = false;
            }
            else
            {
                positionTextBox.Enabled = true;
            }
        }

        private void saveButton_Click(object sender, EventArgs e)
        {
            SaveImage();
        }

        private void generationButton_Click(object sender, EventArgs e)
        {
            pythonLaunch();
        }

        private void pythonLaunch()
        {
            Process cmd = GenerateCmd();
            CmdAction("python " + pythonPath, cmd);
            ChangeImage();
        }

        private Process GenerateCmd()
        {
            Process cmd = new Process();

            cmd.StartInfo.Arguments = $"/c python {pythonPath}";
            cmd.StartInfo.EnvironmentVariables["PYTHONUTF8"] = "1";
            cmd.StartInfo.StandardOutputEncoding = Encoding.UTF8;
            cmd.StartInfo.StandardErrorEncoding = Encoding.UTF8;

            cmd.StartInfo.FileName = cmdStr;
            cmd.StartInfo.RedirectStandardInput = true;
            cmd.StartInfo.RedirectStandardOutput = true;
            cmd.StartInfo.RedirectStandardError = true;

            cmd.StartInfo.CreateNoWindow = true;
            cmd.StartInfo.UseShellExecute = false;
            cmd.Start();
            return cmd;
        }

        private void ChangeImage()
        {
            graphPictureBox.ImageLocation = tempFolder + fileName;
        }

        private static void CmdAction(string line, Process cmd)
        {
            cmd.StandardInput.WriteLine("chcp 65001");


            cmd.StandardInput.WriteLine(line);
            cmd.StandardInput.WriteLine("exit");
            cmd.StandardInput.Flush();
            cmd.StandardInput.Close();

            string output = cmd.StandardOutput.ReadToEnd();
            string error = cmd.StandardError.ReadToEnd();

            cmd.WaitForExit();
        }
    }
}