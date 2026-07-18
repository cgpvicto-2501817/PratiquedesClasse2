namespace Banque
{
    /// <summary>
    /// 
    /// </summary>
    public class LaBanque
    {
        private string _nomBanque;
        private List<Client> _clients;

        /// <summary>
        /// 
        /// </summary>
        /// <param name="nomBanque"></param>
        /// <param name="clients"></param>
        public LaBanque(string nomBanque, List<Client> clients)
        {
            NomBanque = nomBanque;
            Clients = clients;
        }

        /// <summary>
        /// 
        /// </summary>
        /// <param name="client"></param>
        public void AjouterClient(Client client)
        {
            _clients.Add(client);
        }

        /// <summary>
        /// 
        /// </summary>
        public string NomBanque 
        { 
            get => _nomBanque;
           private set
            { 
             _nomBanque = value;
            }
        }
        public List<Client> Clients 
        { 
            get => _clients;
           private set
            { 
             _clients = value;
            }
        }

       
    }
}
