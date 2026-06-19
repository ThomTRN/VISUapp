namespace VISUApp
{
    partial class GraphPopUp
    {
        /// <summary>
        /// Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        /// Required method for Designer support - do not modify
        /// the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            System.ComponentModel.ComponentResourceManager resources = new System.ComponentModel.ComponentResourceManager(typeof(GraphPopUp));
            graphPictureBox = new PictureBox();
            yearMinUpDown = new NumericUpDown();
            yearMaxUpDown = new NumericUpDown();
            label1 = new Label();
            label2 = new Label();
            label3 = new Label();
            perimeterComboBox = new ComboBox();
            label4 = new Label();
            positionTextBox = new TextBox();
            generationButton = new Button();
            labelTest = new Label();
            saveButton = new Button();
            eventComboBox = new ComboBox();
            depComboBox = new ComboBox();
            ((System.ComponentModel.ISupportInitialize)graphPictureBox).BeginInit();
            ((System.ComponentModel.ISupportInitialize)yearMinUpDown).BeginInit();
            ((System.ComponentModel.ISupportInitialize)yearMaxUpDown).BeginInit();
            SuspendLayout();
            // 
            // graphPictureBox
            // 
            graphPictureBox.BackColor = Color.White;
            graphPictureBox.Image = (Image)resources.GetObject("graphPictureBox.Image");
            graphPictureBox.Location = new Point(11, 10);
            graphPictureBox.Name = "graphPictureBox";
            graphPictureBox.Size = new Size(600, 281);
            graphPictureBox.SizeMode = PictureBoxSizeMode.StretchImage;
            graphPictureBox.TabIndex = 0;
            graphPictureBox.TabStop = false;
            // 
            // yearMinUpDown
            // 
            yearMinUpDown.Font = new Font("Microsoft Sans Serif", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            yearMinUpDown.Location = new Point(12, 324);
            yearMinUpDown.Maximum = new decimal(new int[] { 2026, 0, 0, 0 });
            yearMinUpDown.Minimum = new decimal(new int[] { 1901, 0, 0, 0 });
            yearMinUpDown.Name = "yearMinUpDown";
            yearMinUpDown.Size = new Size(71, 21);
            yearMinUpDown.TabIndex = 1;
            yearMinUpDown.Value = new decimal(new int[] { 1901, 0, 0, 0 });
            // 
            // yearMaxUpDown
            // 
            yearMaxUpDown.Font = new Font("Microsoft Sans Serif", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            yearMaxUpDown.Location = new Point(129, 324);
            yearMaxUpDown.Maximum = new decimal(new int[] { 2026, 0, 0, 0 });
            yearMaxUpDown.Minimum = new decimal(new int[] { 1901, 0, 0, 0 });
            yearMaxUpDown.Name = "yearMaxUpDown";
            yearMaxUpDown.Size = new Size(71, 21);
            yearMaxUpDown.TabIndex = 2;
            yearMaxUpDown.Value = new decimal(new int[] { 2026, 0, 0, 0 });
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.Font = new Font("Microsoft Sans Serif", 9F, FontStyle.Bold);
            label1.ForeColor = Color.White;
            label1.Location = new Point(10, 302);
            label1.Name = "label1";
            label1.Size = new Size(120, 15);
            label1.TabIndex = 3;
            label1.Text = "Période de temps";
            // 
            // label2
            // 
            label2.AutoSize = true;
            label2.Font = new Font("Microsoft Sans Serif", 9F, FontStyle.Bold);
            label2.ForeColor = Color.White;
            label2.Location = new Point(99, 326);
            label2.Name = "label2";
            label2.Size = new Size(15, 15);
            label2.TabIndex = 4;
            label2.Text = "à";
            // 
            // label3
            // 
            label3.AutoSize = true;
            label3.Font = new Font("Microsoft Sans Serif", 9F, FontStyle.Bold);
            label3.ForeColor = Color.White;
            label3.Location = new Point(12, 361);
            label3.Name = "label3";
            label3.Size = new Size(70, 15);
            label3.TabIndex = 5;
            label3.Text = "Périmètre";
            // 
            // perimeterComboBox
            // 
            perimeterComboBox.Font = new Font("Microsoft Sans Serif", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            perimeterComboBox.FormattingEnabled = true;
            perimeterComboBox.Items.AddRange(new object[] { "Regional", "Departemental", "Communal" });
            perimeterComboBox.Location = new Point(12, 378);
            perimeterComboBox.Name = "perimeterComboBox";
            perimeterComboBox.Size = new Size(121, 23);
            perimeterComboBox.TabIndex = 6;
            perimeterComboBox.Text = "Regionnal";
            perimeterComboBox.SelectedIndexChanged += perimeterComboBox_SelectedIndexChanged;
            // 
            // label4
            // 
            label4.AutoSize = true;
            label4.Font = new Font("Microsoft Sans Serif", 9F, FontStyle.Bold);
            label4.ForeColor = Color.White;
            label4.Location = new Point(10, 418);
            label4.Name = "label4";
            label4.Size = new Size(59, 15);
            label4.TabIndex = 7;
            label4.Text = "Position";
            // 
            // positionTextBox
            // 
            positionTextBox.Font = new Font("Microsoft Sans Serif", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            positionTextBox.Location = new Point(12, 437);
            positionTextBox.Name = "positionTextBox";
            positionTextBox.Size = new Size(185, 21);
            positionTextBox.TabIndex = 8;
            // 
            // generationButton
            // 
            generationButton.Font = new Font("Microsoft Sans Serif", 12F, FontStyle.Regular, GraphicsUnit.Point, 0);
            generationButton.Location = new Point(486, 393);
            generationButton.Name = "generationButton";
            generationButton.Size = new Size(126, 33);
            generationButton.TabIndex = 9;
            generationButton.Text = "Générer";
            generationButton.UseVisualStyleBackColor = true;
            generationButton.Click += generationButton_Click;
            // 
            // labelTest
            // 
            labelTest.AutoSize = true;
            labelTest.Font = new Font("Comic Sans MS", 15.75F, FontStyle.Bold, GraphicsUnit.Point, 0);
            labelTest.ForeColor = Color.White;
            labelTest.Location = new Point(527, 361);
            labelTest.Name = "labelTest";
            labelTest.Size = new Size(74, 30);
            labelTest.TabIndex = 10;
            labelTest.Text = "label5";
            // 
            // saveButton
            // 
            saveButton.Font = new Font("Microsoft Sans Serif", 11.25F, FontStyle.Regular, GraphicsUnit.Point, 0);
            saveButton.Location = new Point(486, 432);
            saveButton.Name = "saveButton";
            saveButton.Size = new Size(126, 33);
            saveButton.TabIndex = 11;
            saveButton.Text = "Enregistrer";
            saveButton.UseVisualStyleBackColor = true;
            saveButton.Click += saveButton_Click;
            // 
            // eventComboBox
            // 
            eventComboBox.FormattingEnabled = true;
            eventComboBox.Items.AddRange(new object[] { "Tempête", "Eboulement et/ou Chute de Blocs", "Inondations et/ou Coulées de Boue", "Chocs Mécaniques liés à l'action des Vagues", "Effondrement et/ou Affaisement", "Inondations Remontée Nappe", "Eboulement ou chutes de pierres et de blocs", "Nucléaire", "Affaissements et effondrements d'origine anthropique (anciennes carrières souterraines, hors mines)", "Feu de forêt", "Mouvement de terrain", "Rupture de barrage", "Foudre", "Grêle", "Phénomène lié à l'atmosphère", "Recul du trait de côte et de falaises", "Transport de marchandises dangereuses", "Glissement de terrain", "Risque industriel", "Par ruissellement et coulée de boue", "Par une crue torrentielle ou à montée rapide de cours d'eau", "Sécheresse", "Effet de surpression", "Effet thermique", "Radon", "Secousse Sismique", "Avalanche", "Tempête et grains (vent)", "Tassements différentiels", "Affaissement minier", "Effet toxique", "Séisme", "Inondation", "Avancée dunaire", "Par une crue à débordement lent de cours d'eau", "Par submersion marine", "Neige et pluies verglaçantes" });
            eventComboBox.Location = new Point(12, 436);
            eventComboBox.Name = "eventComboBox";
            eventComboBox.Size = new Size(185, 23);
            eventComboBox.TabIndex = 12;
            eventComboBox.Text = "Tempête";
            eventComboBox.Visible = false;
            // 
            // depComboBox
            // 
            depComboBox.FormattingEnabled = true;
            depComboBox.Items.AddRange(new object[] { "16 - Charente", "17 - Charente-Maritime", "19 - Corrèze", "23 - Creuse", "24 - Dordogne", "33 - Gironde", "40 - Landes", "47 - Lot-et-Garonne", "64 - Pyrénées-Atlantiques", "79 - Deux-Sèvres", "86 - Vienne", "87 - Haute-Vienne" });
            depComboBox.Location = new Point(205, 378);
            depComboBox.Name = "depComboBox";
            depComboBox.Size = new Size(146, 23);
            depComboBox.TabIndex = 13;
            depComboBox.Text = "16 - Charente";
            // 
            // GraphPopUp
            // 
            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            BackColor = Color.FromArgb(222, 0, 0);
            ClientSize = new Size(624, 477);
            Controls.Add(depComboBox);
            Controls.Add(eventComboBox);
            Controls.Add(saveButton);
            Controls.Add(labelTest);
            Controls.Add(generationButton);
            Controls.Add(positionTextBox);
            Controls.Add(label4);
            Controls.Add(perimeterComboBox);
            Controls.Add(label3);
            Controls.Add(label2);
            Controls.Add(label1);
            Controls.Add(yearMaxUpDown);
            Controls.Add(yearMinUpDown);
            Controls.Add(graphPictureBox);
            Name = "GraphPopUp";
            Text = "GraphPopUp";
            ((System.ComponentModel.ISupportInitialize)graphPictureBox).EndInit();
            ((System.ComponentModel.ISupportInitialize)yearMinUpDown).EndInit();
            ((System.ComponentModel.ISupportInitialize)yearMaxUpDown).EndInit();
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private PictureBox graphPictureBox;
        private NumericUpDown yearMinUpDown;
        private NumericUpDown yearMaxUpDown;
        private Label label1;
        private Label label2;
        private Label label3;
        private ComboBox perimeterComboBox;
        private Label label4;
        private TextBox positionTextBox;
        private Button generationButton;
        private Label labelTest;
        private Button saveButton;
        private ComboBox eventComboBox;
        private ComboBox depComboBox;
    }
}