namespace SystemeBancaire
{
    public class CompteBancaire
    {
        public string numeroCompte { get; set; }
        public decimal solde { get; set; }

        public CompteBancaire(string numeroCompte, decimal solde)
        {
            this.numeroCompte = numeroCompte;
            this.solde = solde;
        }
    }
}
