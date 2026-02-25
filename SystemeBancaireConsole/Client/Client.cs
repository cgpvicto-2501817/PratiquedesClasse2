namespace SystemeBancaire
{
    public class Client
    {
        public int clientId { get; set; }
        public string nom { get; set; }
        public List<CompteBancaire> comptes { get; set; }

        public Client(int clientId, string nom)
        {
            this.clientId = clientId;
            this.nom = nom;
            this.comptes = new List<CompteBancaire>();
        }

        public void AjouterCompte(CompteBancaire compte)
        {
            comptes.Add(compte);
        }
    }
}
