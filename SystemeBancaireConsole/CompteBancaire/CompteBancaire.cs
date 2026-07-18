namespace CompteBancaire
{
    public class CompteBancaire
    {
        private string _numeroCompte;
        private decimal _solde;

        public CompteBancaire(string numeroCompte, decimal solde)
        {
            NumeroCompte = numeroCompte;
            Solde = solde;
        }

        public string NumeroCompte { get => _numeroCompte; set => _numeroCompte = value; }
        public decimal Solde { get => _solde; set => _solde = value; }
    }
}
