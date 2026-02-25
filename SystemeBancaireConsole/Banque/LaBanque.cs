namespace SystemeBancaire
{
    public class LaBanque
    {
        public string nomBanque { get; set; }
        public List<Client> clients { get; set; }

        public LaBanque(string nomBanque)
        {
            this.nomBanque = nomBanque;
            this.clients = new List<Client>();
        }

        public void AjouterClient(Client client)
        {
            clients.Add(client);
        }
    }
}
