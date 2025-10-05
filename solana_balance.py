from solders.pubkey import Pubkey # pyright: ignore[reportMissingImports]
from solana.rpc.api import Client # pyright: ignore[reportMissingImports]
from spl.token.constants import TOKEN_PROGRAM_ID, ASSOCIATED_TOKEN_PROGRAM_ID # pyright: ignore[reportMissingImports]
from spl.token.instructions import get_associated_token_address
import os
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

# Solana client
rpcUrl = os.getenv("RPC_URL")
client = Client(rpcUrl)

# Example: Wallet and USDC Mint
wallet_pubkey = Pubkey.from_string()
usdc_mint = Pubkey.from_string("EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v")

# 1. Derive Associated Token Account (ATA) for USDC
usdc_ata = get_associated_token_address(wallet_pubkey, usdc_mint)

print("USDC ATA:", usdc_ata)

# 2. Fetch token balance
resp = client.get_token_account_balance(usdc_ata)
print("USDC Balance:", resp.value.ui_amount, "USDC")
