using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace VISUApp
{
    public class Card
    {
        public string image;
        public string description;
        public string title;
        public int id;

        public Card(string image, string description, string title, int id)
        {
            this.image = image;
            this.description = description;
            this.title = title;
            this.id = id;
        }
    }
}
