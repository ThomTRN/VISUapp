using Microsoft.VisualBasic.Devices;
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
<<<<<<< HEAD
<<<<<<< HEAD
        int[] years;
        string[] cities;
        string[] departments;
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
        string zone = "Régional";
        string eventString = "Tempête";
        string pythonFolder = "";
        string position = "Nouvelle-Aquitaine";
        string depId = "33";
        string[] catastropheList = ["Inondations et/ou Coulées de Boue", "Chocs Mécaniques liés à l'action des Vagues", "Inondations Remontée Nappe", "Mouvement de Terrain", "Sécheresse" ];
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883

        private readonly string cmdStr;
        private string tempFolder;
        private string pythonPath;
        private string fileName;

        public GraphPopUp(string id)
        {
            InitializeComponent();
            this.id = id;
            cmdStr = "powershell.exe";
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

            pythonFolder = Path.Combine(di.FullName, "Python-files");

            switch (id)
            {
                case "id1":
<<<<<<< HEAD
<<<<<<< HEAD
                    yearMaxUpDown.Maximum = 2025;
=======
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
                    fileName = "Graph-Radar.png";
                    break;
                case "id2":
                    positionTextBox.Visible = false;
                    perimeterComboBox.Visible = false;
                    label3.Visible = false;
                    label2.Visible = false;
                    label1.Visible = false;
                    depComboBox.Visible = false;
                    yearMaxUpDown.Visible = false;
                    yearMinUpDown.Visible = false;

                    eventComboBox.Enabled = true;
                    eventComboBox.Visible = true;

                    label4.Text = "Evenements";
                    fileName = "Graph-Sankey.png";
                    break;
                case "id3":
                    positionTextBox.Visible = false;
                    label4.Text = "Evenements";
                    perimeterComboBox.SelectedIndex = 2;

                    perimeterComboBox.Visible = false;
                    label3.Visible = false;

                    eventComboBox.Enabled = true;
                    eventComboBox.Visible = true;
                    eventComboBox.Items.Clear();
                    foreach (string s in catastropheList)
                    {
                        eventComboBox.Items.Add(s);
                    }
                    eventComboBox.Text = eventComboBox.Items[0].ToString();
                    fileName = "scatterPlot.png";
                    break;
                case "id3":
                    positionTextBox.Visible = false;
                    label4.Text = "Evenements";
                    perimeterComboBox.SelectedIndex = 2;

                    perimeterComboBox.Visible = false;
                    label3.Visible = false;

                    eventComboBox.Enabled = true;
                    eventComboBox.Visible = true;
                    eventComboBox.Items.Clear();
                    foreach (string s in catastropheList)
                    {
                        eventComboBox.Items.Add(s);
                    }
                    eventComboBox.Text = eventComboBox.Items[0].ToString();
                    fileName = "scatterPlot.png";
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
            if (perimeterComboBox.SelectedIndex == 1)
            {
                depComboBox.Enabled = true;
                positionTextBox.Enabled = false;
            }
            else if (perimeterComboBox.SelectedIndex == 2)
            {
                depComboBox.Enabled = true;
                positionTextBox.Enabled = true;
            }
            else
            {
                depComboBox.Enabled = false;
                positionTextBox.Enabled = false;
            }
        }

        private void saveButton_Click(object sender, EventArgs e)
        {
            SaveImage();
        }

        private void generationButton_Click(object sender, EventArgs e)
        {
            position = positionTextBox.Text;
            zone = perimeterComboBox.Text;
            if (position == "")
            {
                position = depComboBox.Text.Split(' ')[2];
            }
            eventString = eventComboBox.Text;
            depId = depComboBox.Text.Split(' ')[0];
            pythonLaunch();
        }

        private void pythonLaunch()
        {
            Process cmd = GenerateCmd();
<<<<<<< HEAD
<<<<<<< HEAD
            CmdAction("python " + pythonPath, cmd);
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883

            switch (id)
            {
                case "id1":
                    string scriptPath1 = Path.Combine(pythonFolder, "radar_chart_air.py");
                    pythonPath = $"'{scriptPath1}' '{yearMinUpDown.Value}' '{yearMaxUpDown.Value}' '{position}' '{zone}' '{depId}'";
                    break;
                case "id2":
                    string scriptPath2 = Path.Combine(pythonFolder, "sankey_chart.py");
                    pythonPath = $"'{scriptPath2}' '{eventString}'";
                    break;
                case "id3":
                    string scriptPath3 = Path.Combine(pythonFolder, "scatterPlot.py");
                    pythonPath = $"'{scriptPath3}' '{position}' '{eventComboBox.Text}' '{yearMinUpDown.Value}' '{yearMaxUpDown.Value}'";
                    break;
            }

            cmd.StartInfo.Arguments = $"-Command \"$OutputEncoding = [System.Text.Encoding]::UTF8; python {pythonPath}\"";

            cmd.Start();

            CmdAction(cmd);
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
            ChangeImage();
        }

        private Process GenerateCmd()
        {
            Process cmd = new Process();

            cmd.StartInfo.EnvironmentVariables["PYTHONUTF8"] = "1";
            cmd.StartInfo.StandardOutputEncoding = Encoding.UTF8;
            cmd.StartInfo.StandardErrorEncoding = Encoding.UTF8;

<<<<<<< HEAD
<<<<<<< HEAD
            cmd.StartInfo.FileName = cmdStr;
            cmd.StartInfo.RedirectStandardInput = true;
=======
            cmd.StartInfo.FileName = cmdStr; // powershell.exe

            cmd.StartInfo.RedirectStandardInput = false;
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
            cmd.StartInfo.FileName = cmdStr; // powershell.exe

            cmd.StartInfo.RedirectStandardInput = false;
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
            cmd.StartInfo.RedirectStandardOutput = true;
            cmd.StartInfo.RedirectStandardError = true;

            cmd.StartInfo.CreateNoWindow = true;
            cmd.StartInfo.UseShellExecute = false;

            return cmd;
        }

        private void ChangeImage()
        {
            graphPictureBox.ImageLocation = tempFolder + fileName;
        }

        private static void CmdAction(Process cmd)
        {
<<<<<<< HEAD
<<<<<<< HEAD
            cmd.StandardInput.WriteLine("chcp 65001");


            cmd.StandardInput.WriteLine(line);
            cmd.StandardInput.WriteLine("exit");
            cmd.StandardInput.Flush();
            cmd.StandardInput.Close();

=======
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
            string output = cmd.StandardOutput.ReadToEnd();
            string error = cmd.StandardError.ReadToEnd();

            cmd.WaitForExit();
<<<<<<< HEAD
<<<<<<< HEAD
=======
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883

            if (!string.IsNullOrWhiteSpace(error) && error.Contains("Traceback"))
            {
                string messageComplet = $"Sortie console Python :\n{output}\n\nDétail de l'erreur :\n{error}";

                MessageBox.Show(messageComplet,
                                "Erreur Python",
                                MessageBoxButtons.OK,
                                MessageBoxIcon.Error);
            }
<<<<<<< HEAD
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
        }
    }
}