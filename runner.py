import asyncio
import logging
import signal
import sys
from typing import Dict, List, Optional, Any  # importações comuns do typing
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime, timedelta
from src.trading_bot import TradingBot
import pandas as pd

from .exchange import BybitExchange
from .strategy import TradingStrategy
from .risk_management import RiskManager
from .order_manager import OrderManager
from .telegram_notifier import TelegramNotifier
from .backtester import Backtester

logger = logging.getLogger(__name__)

# Main execution - ATUALIZE ESTA PARTE NO FINAL DO runner.py
import asyncio
import signal
from src.trading_bot import TradingBot
import json
import os

async def main():
    config_path = os.path.join(os.path.dirname(__file__), "..", "config.json")
    with open("C:/Users/alyso/Downloads/trading-bot/config/config.json") as f:
        config = json.load(f)

    bot = TradingBot(config)
    await bot.initialize()  # Inicializa o bot e conecta à exchange

    # Cria evento para controlar shutdown
    stop_event = asyncio.Event()

    # Função para capturar sinais de saída
    def shutdown_signal(*_):
        print("INFO: Received shutdown signal, stopping bot...")
        stop_event.set()

    # Registra sinais de CTRL+C ou encerramento
    loop = asyncio.get_running_loop()
    loop.add_signal_handler(signal.SIGINT, shutdown_signal)
    loop.add_signal_handler(signal.SIGTERM, shutdown_signal)

    # Espera até que o shutdown seja chamado
    await stop_event.wait()
    await bot.close()  # Fecha a sessão do exchange

if __name__ == "__main__":
    asyncio.run(main())
