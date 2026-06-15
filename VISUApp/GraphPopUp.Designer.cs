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
            ((System.ComponentModel.ISupportInitialize)graphPictureBox).BeginInit();
            ((System.ComponentModel.ISupportInitialize)yearMinUpDown).BeginInit();
            ((System.ComponentModel.ISupportInitialize)yearMaxUpDown).BeginInit();
            SuspendLayout();
            // 
            // graphPictureBox
            // 
            graphPictureBox.BackColor = Color.White;
            graphPictureBox.Image = (Image)resources.GetObject("graphPictureBox.Image");
            graphPictureBox.Location = new Point(9, 12);
            graphPictureBox.Name = "graphPictureBox";
            graphPictureBox.Size = new Size(256, 192);
            graphPictureBox.SizeMode = PictureBoxSizeMode.StretchImage;
            graphPictureBox.TabIndex = 0;
            graphPictureBox.TabStop = false;
            // 
            // yearMinUpDown
            // 
            yearMinUpDown.Font = new Font("Roboto SemiBold", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            yearMinUpDown.Location = new Point(284, 57);
            yearMinUpDown.Maximum = new decimal(new int[] { 2026, 0, 0, 0 });
            yearMinUpDown.Minimum = new decimal(new int[] { 1901, 0, 0, 0 });
            yearMinUpDown.Name = "yearMinUpDown";
            yearMinUpDown.Size = new Size(71, 22);
            yearMinUpDown.TabIndex = 1;
            yearMinUpDown.Value = new decimal(new int[] { 1901, 0, 0, 0 });
            // 
            // yearMaxUpDown
            // 
            yearMaxUpDown.Font = new Font("Roboto SemiBold", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            yearMaxUpDown.Location = new Point(400, 57);
            yearMaxUpDown.Maximum = new decimal(new int[] { 2026, 0, 0, 0 });
            yearMaxUpDown.Minimum = new decimal(new int[] { 1901, 0, 0, 0 });
            yearMaxUpDown.Name = "yearMaxUpDown";
            yearMaxUpDown.Size = new Size(71, 22);
            yearMaxUpDown.TabIndex = 2;
            yearMaxUpDown.Value = new decimal(new int[] { 2026, 0, 0, 0 });
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.Font = new Font("Roboto SemiBold", 9F, FontStyle.Bold);
            label1.ForeColor = Color.White;
            label1.Location = new Point(281, 31);
            label1.Name = "label1";
            label1.Size = new Size(100, 14);
            label1.TabIndex = 3;
            label1.Text = "Période de temps";
            // 
            // label2
            // 
            label2.AutoSize = true;
            label2.Font = new Font("Roboto SemiBold", 9F, FontStyle.Bold);
            label2.ForeColor = Color.White;
            label2.Location = new Point(369, 61);
            label2.Name = "label2";
            label2.Size = new Size(13, 14);
            label2.TabIndex = 4;
            label2.Text = "à";
            // 
            // label3
            // 
            label3.AutoSize = true;
            label3.Font = new Font("Roboto SemiBold", 9F, FontStyle.Bold);
            label3.ForeColor = Color.White;
            label3.Location = new Point(281, 108);
            label3.Name = "label3";
            label3.Size = new Size(58, 14);
            label3.TabIndex = 5;
            label3.Text = "Périmètre";
            // 
            // perimeterComboBox
            // 
            perimeterComboBox.Font = new Font("Roboto SemiBold", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            perimeterComboBox.FormattingEnabled = true;
            perimeterComboBox.Items.AddRange(new object[] { "Régional", "Départemental", "Communal" });
            perimeterComboBox.Location = new Point(284, 125);
            perimeterComboBox.Name = "perimeterComboBox";
            perimeterComboBox.Size = new Size(121, 22);
            perimeterComboBox.TabIndex = 6;
            perimeterComboBox.Text = "Régionnal";
            perimeterComboBox.SelectedIndexChanged += perimeterComboBox_SelectedIndexChanged;
            // 
            // label4
            // 
            label4.AutoSize = true;
            label4.Font = new Font("Roboto SemiBold", 9F, FontStyle.Bold);
            label4.ForeColor = Color.White;
            label4.Location = new Point(284, 178);
            label4.Name = "label4";
            label4.Size = new Size(52, 14);
            label4.TabIndex = 7;
            label4.Text = "Position";
            // 
            // positionTextBox
            // 
            positionTextBox.Font = new Font("Roboto SemiBold", 9F, FontStyle.Bold, GraphicsUnit.Point, 0);
            positionTextBox.Location = new Point(286, 197);
            positionTextBox.Name = "positionTextBox";
            positionTextBox.Size = new Size(185, 22);
            positionTextBox.TabIndex = 8;
            // 
            // generationButton
            // 
            generationButton.Font = new Font("EloquentJFRegularPro", 12F, FontStyle.Regular, GraphicsUnit.Point, 0);
            generationButton.Location = new Point(317, 247);
            generationButton.Name = "generationButton";
            generationButton.Size = new Size(126, 33);
            generationButton.TabIndex = 9;
            generationButton.Text = "Générer";
            generationButton.UseVisualStyleBackColor = true;
<<<<<<< HEAD
            generationButton.Click += generationButton_Click;
=======
>>>>>>> 64182351c60f2a73de9b150a87423a54889ebfa2
            // 
            // labelTest
            // 
            labelTest.AutoSize = true;
            labelTest.Font = new Font("Comic Sans MS", 15.75F, FontStyle.Bold, GraphicsUnit.Point, 0);
            labelTest.ForeColor = Color.White;
            labelTest.Location = new Point(93, 246);
            labelTest.Name = "labelTest";
            labelTest.Size = new Size(74, 30);
            labelTest.TabIndex = 10;
            labelTest.Text = "label5";
            // 
            // saveButton
            // 
            saveButton.Font = new Font("EloquentJFRegularPro", 11.25F, FontStyle.Regular, GraphicsUnit.Point, 0);
            saveButton.Location = new Point(317, 286);
            saveButton.Name = "saveButton";
            saveButton.Size = new Size(126, 33);
            saveButton.TabIndex = 11;
            saveButton.Text = "Enregistrer";
            saveButton.UseVisualStyleBackColor = true;
            saveButton.Click += saveButton_Click;
            // 
            // GraphPopUp
            // 
            AutoScaleDimensions = new SizeF(7F, 15F);
            AutoScaleMode = AutoScaleMode.Font;
            BackColor = Color.FromArgb(222, 0, 0);
            ClientSize = new Size(496, 345);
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
    }
}