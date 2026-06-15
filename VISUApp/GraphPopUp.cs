using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Diagnostics;
using System.Drawing;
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
            pythonPath = @"..\Python-files\";
            tempFolder = "C:/Temp/";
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
            switch (id)
            {
                case "id1":
                    yearMaxUpDown.Maximum = 2025;
                    fileName = "Graph-Camembert.png";
                    pythonPath += "test-graph.py";
                    break;
                case "id2":
                    yearMaxUpDown.Maximum = 1967;
                    fileName = "Graph-Radar.png";
                    pythonPath += "test2-graph.py";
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
            Process cmd = new();
            cmd.StartInfo.FileName = cmdStr;
            cmd.StartInfo.RedirectStandardInput = true;
            cmd.StartInfo.RedirectStandardOutput = true;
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
            cmd.StandardInput.WriteLine(line);
            cmd.StandardInput.Flush();
            cmd.StandardInput.Close();
            cmd.WaitForExit();
        }
    }
}
