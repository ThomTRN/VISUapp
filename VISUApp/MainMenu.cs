using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Diagnostics;
using System.Drawing;
using System.Linq;
using System.Reflection;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace VISUApp
{
    public partial class MainMenu : Form
    {
        List<Card> cards = new();
        int y;

        public MainMenu()
        {
            InitializeComponent();
            y = mainPanel.Location.Y;
<<<<<<< HEAD
<<<<<<< HEAD
            Card c = new("https://www.ville-vezinlecoquet.fr/medias/2020/11/grand-froid-canicule.jpg", "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus et elit mollis, vulputate justo aliquet, eleifend urna. Proin pellentesque accumsan lorem vel pulvinar.", "Canicule", 1);
            Card c2 = new("https://i.notretemps.com/1200x0/smart/2022/08/18/photo-orage-france.jpeg", "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Vivamus et elit mollis, vulputate justo aliquet, eleifend urna. Proin pellentesque accumsan lorem vel pulvinar.", "Orage", 2);
=======
            Card c = new("https://www.camfil.com/dfsmedia/baeefe6b74df44be8a2bccfb2c57af8e/38133-source/fotolia-98240623-subscription-monthly-l", "La pollution de l'air reste un enjeu sérieux de santé publique en Nouvelle-Aquitaine, que ce soit en ruralité ou en ville nous sommes tous concernés par ce phénomène. Ce graphique radar permet de comprendre cet enjeu dans la région que ce soit les particules fines ou encore des pollutions moins connues comme le dioxyde d'azote.", "Pollution de l'air", 1);
            Card c2 = new("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTeRR4Q62Z7N22wcSDInNslp0OFjQm-c3WB3uxMQ7HM7Id6B1yOW49H3-ue&s=10", "Avec les enjeux du réchauffement climatique, de nombreux nouveaux sinistres existent désormais au sein de la Région, cela peut concerner jusqu'à 5000 communes pour certaines ! Ce graphique de vous permettra de mieux comprendre la répartition des sinistres dans la région, choissisez un sinistre et analysez le résultat.", "Sinistres et catastrophes", 2);
            Card c3 = new("https://cloudfront-eu-central-1.images.arcpublishing.com/leparisien/TF3MKSFN3JW4NW4GALBJ2DL3MQ.jpg", "Avec les enjeux du réchauffement climatique, de nombreux nouveaux sinistres existent désormais au sein de la Région, cela peut concerner jusqu'à 5000 communes pour certaines ! Ce graphique de vous permettra de mieux comprendre la fréquence des sinistres dans la région, choissisez un sinistre et analysez le résultat.", "Fréquences des catastrophes", 3);
>>>>>>> 1740894 (final C# update, all python are functionnal inside)
=======
            Card c = new("https://www.camfil.com/dfsmedia/baeefe6b74df44be8a2bccfb2c57af8e/38133-source/fotolia-98240623-subscription-monthly-l", "La pollution de l'air reste un enjeu sérieux de santé publique en Nouvelle-Aquitaine, que ce soit en ruralité ou en ville nous sommes tous concernés par ce phénomène. Ce graphique radar permet de comprendre cet enjeu dans la région que ce soit les particules fines ou encore des pollutions moins connues comme le dioxyde d'azote.", "Pollution de l'air", 1);
            Card c2 = new("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTeRR4Q62Z7N22wcSDInNslp0OFjQm-c3WB3uxMQ7HM7Id6B1yOW49H3-ue&s=10", "Avec les enjeux du réchauffement climatique, de nombreux nouveaux sinistres existent désormais au sein de la Région, cela peut concerner jusqu'à 5000 communes pour certaines ! Ce graphique de vous permettra de mieux comprendre la répartition des sinistres dans la région, choissisez un sinistre et analysez le résultat.", "Sinistres et catastrophes", 2);
            Card c3 = new("https://cloudfront-eu-central-1.images.arcpublishing.com/leparisien/TF3MKSFN3JW4NW4GALBJ2DL3MQ.jpg", "Avec les enjeux du réchauffement climatique, de nombreux nouveaux sinistres existent désormais au sein de la Région, cela peut concerner jusqu'à 5000 communes pour certaines ! Ce graphique de vous permettra de mieux comprendre la fréquence des sinistres dans la région, choissisez un sinistre et analysez le résultat.", "Fréquences des catastrophes", 3);
>>>>>>> fc2ad1df0c55a83da3413464b201fa0e9891f883
            cards.Add(c);
            cards.Add(c2);
            cards.Add(c3);
            Start();
        }

        public void Start()
        {
            CreateCards();
        }

        public void CreateCards()
        {
            int currentY = 0;

            foreach (Card c in cards)
            {
                Panel panel = new Panel();
                panel.Name = "id" + c.id;
                panel.Size = new Size(950, 200);
                panel.Location = new Point(0, currentY);

                PictureBox pictureBox = new PictureBox();
                pictureBox.ImageLocation = c.image;
                pictureBox.Location = new Point(0, 0);
                pictureBox.Size = new Size(210, 210);
                pictureBox.SizeMode = PictureBoxSizeMode.StretchImage;

                Label label = new Label();
                label.Text = c.title;
                label.Location = new Point(220, 5);
                label.Font = new Font("EloquentJFRegularPro", 20);
                label.AutoSize = true;
                label.BackColor = Color.Transparent;

                Label labelDesc = new Label();
                labelDesc.Text = c.description;
                labelDesc.Location = new Point(220, 60);
                labelDesc.Font = new Font("Roboto", 12);
                labelDesc.Size = new Size(655, 120);

                panel.Controls.Add(label);
                panel.Controls.Add(labelDesc);
                panel.Controls.Add(pictureBox);
                
                panel.MouseEnter += new EventHandler(panel_MouseEnter);
                panel.MouseLeave += new EventHandler(panel_MouseLeave);
                panel.Click += new EventHandler(panel_OnClick);

                foreach (Control child in panel.Controls)
                {
                    child.MouseEnter += panel_MouseEnter;
                    child.MouseLeave += panel_MouseLeave;
                    child.Click += panel_OnClick;
                }


                mainPanel.Controls.Add(panel);

                currentY += 210;
            }
        }

        public void panel_MouseEnter(object? sender, EventArgs e)
        {
            Cursor = Cursors.Hand;
        }

        public void panel_OnClick(object? sender, EventArgs e)
        {
            Panel? panel = sender as Panel;
            if (panel == null && sender is Control control)
            {
                panel = control.Parent as Panel;
            }

            if (panel == null) return;

            var formsToDispose = Application.OpenForms.Cast<Form>()
                                                          .Where(f => f.Name == "GraphPopUp")
                                                          .ToList();

            foreach (Form frm in formsToDispose)
            {
                if (frm.Name == "GraphPopUp")
                {
                    frm.Dispose();
                }
            }

            GraphPopUp g = new GraphPopUp(panel.Name);
            g.Show();
        }

        public void panel_MouseLeave(object? sender, EventArgs e)
        {
            Cursor = Cursors.Default;
        }
    }
}
