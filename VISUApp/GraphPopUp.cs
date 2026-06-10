using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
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

        public GraphPopUp(string id)
        {
            InitializeComponent();
            this.id = id;
            Start();
        }

        public void Start()
        {
            perimeterComboBox.SelectedIndex = 0;
            labelTest.Text = id;
            SetupValues();
        }

        public void SetupValues()
        {
            //PLACEHOLDER: ONLY FOR TESTS PURPOSES IT WILL BE CHANGED, BUT THE SWITCH WILL REMAIN OVERALL
            switch (id)
            {
                case "id1":
                    yearMaxUpDown.Maximum = 2025;
                    break;
                case "id2":
                    yearMaxUpDown.Maximum = 1967;
                    break;
                default:
                    break;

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
    }
}
