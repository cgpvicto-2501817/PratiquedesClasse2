using SystemeBancaire;

namespace Client
{
    public class Client
    {
        /// <summary>
        /// 
        /// </summary>
        private int _clientId;
        private string _nom;
        private List<CompteBancaire> _comptes;

        public Client(int clientId, string nom)
        {
            ClientId = clientId;
            Nom = nom;
        }

        /// <summary>
        /// 
        /// </summary>
        /// <param name="compte"></param>
        public void AjouterCompte(CompteBancaire compte)
        {
            Comptes.Add(compte);
        }

        /// <summary>
        /// 
        /// </summary>
        public int ClientId 
        { 
            get => _clientId;
            private set 
            {
                if (value <= 0)
                {
                    throw new ArgumentException("doit etre superieur de zero ");

                }
                _clientId = value; 
            }
        }

        /// <summary>
        /// 
        /// </summary>
        public string Nom 
        {
            get => _nom;
            private set
            {
                if (string.IsNullOrWhiteSpace(value))
                {
                    throw new ArgumentNullException("ne peut pas etre null");
                }
            _nom = value;
            }
        }

        /// <summary>
        /// 
        /// </summary>
        public List<CompteBancaire> Comptes 
        {
            get => _comptes;
            private set 
            {
                _comptes = value; 
            }
        }

       
    }
}
