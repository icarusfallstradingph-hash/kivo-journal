//+------------------------------------------------------------------+
//| Kivo Sync for MetaTrader 5                                        |
//| Sends your closed trades to your Kivo journal.                    |
//| It never opens, closes or changes a trade.                        |
//+------------------------------------------------------------------+
#property copyright "Kivo"
#property version   "1.10"
#property description "Kivo Sync sends each closed trade to your Kivo journal account."
#property description "It only reads your history. It never opens, closes or changes trades."

input string SyncKey           = "";  // Sync key (copy it from Kivo > Add your trades > Auto sync)
input int    HistoryDays       = 0;   // Also send trades closed in the last N days (0 = only new trades)
input int    CheckEverySeconds = 15;  // How often to check for closed trades

const string KIVO_URL  = "https://vaxamufrewnsujgyrpwn.supabase.co/rest/v1/rpc/kivo_sync_push";
const string KIVO_STATUS_URL = "https://vaxamufrewnsujgyrpwn.supabase.co/rest/v1/rpc/kivo_sync_status";
const string KIVO_HOST = "https://vaxamufrewnsujgyrpwn.supabase.co";
const string KIVO_KEY  = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZheGFtdWZyZXduc3VqZ3lycHduIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTY0MjE3NTUsImV4cCI6MjExMTk5Nzc1NX0._3epUNGAobb6cfPNd-zpCOvPWTcRa-1ppBPNYNGj_sw";

string   gKey;
string   gVar;
datetime gMark = 0;
int      gSent = 0;
string   gStatus = "starting";

datetime NowServer()
  {
   datetime t = TimeTradeServer();
   if(t < 1000000) t = TimeCurrent();
   if(t < 1000000) t = TimeLocal();
   return t;
  }

string Esc(string s)
  {
   StringReplace(s, "\\", "\\\\");
   StringReplace(s, "\"", "\\\"");
   return s;
  }

string Num(double v, int d) { return DoubleToString(v, d); }

void Show()
  {
   Comment("Kivo Sync  |  ", gStatus, "  |  trades sent this session: ", gSent);
  }

int OnInit()
  {
   gKey = SyncKey;
   StringTrimLeft(gKey);
   StringTrimRight(gKey);
   if(StringLen(gKey) != 36)
     {
      Alert("Kivo Sync: paste the 36-character sync key from Kivo into the SyncKey input.");
      return(INIT_PARAMETERS_INCORRECT);
     }
   gVar = "KivoSync_" + IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)) + "_" + StringSubstr(gKey, 0, 8);
   datetime now = NowServer();
   if(GlobalVariableCheck(gVar))
      gMark = (datetime)GlobalVariableGet(gVar);
   else
      gMark = now;
   if(HistoryDays > 0 && now - HistoryDays * 86400 < gMark)
      gMark = now - HistoryDays * 86400;
   GlobalVariableSet(gVar, (double)gMark);

   if(!Push("", true)) { Show(); }
   EventSetTimer(MathMax(10, CheckEverySeconds));
   Sync();
   PushStatus();
   return(INIT_SUCCEEDED);
  }

void OnDeinit(const int reason)
  {
   EventKillTimer();
   Comment("");
  }

void OnTimer() { Sync(); PushStatus(); }

// Sends a batch (a JSON list body without brackets). Returns true when Kivo accepted it.
bool Push(string items, bool hello)
  {
   string body = "{\"p_token\":\"" + Esc(gKey) + "\",\"p_trades\":[" + items + "]}";
   char data[];
   int n = StringToCharArray(body, data, 0, WHOLE_ARRAY, CP_UTF8);
   if(n > 0) ArrayResize(data, n - 1);
   char res[];
   string resHeaders;
   string headers = "Content-Type: application/json\r\napikey: " + KIVO_KEY + "\r\nAuthorization: Bearer " + KIVO_KEY + "\r\n";
   ResetLastError();
   int code = WebRequest("POST", KIVO_URL, headers, 15000, data, res, resHeaders);
   if(code == -1)
     {
      int err = GetLastError();
      if(err == 4014)
         gStatus = "allow " + KIVO_HOST + " in Tools > Options > Expert Advisors > Allow WebRequest";
      else
         gStatus = "no connection (error " + IntegerToString(err) + "), will retry";
      Show();
      return(false);
     }
   string reply = CharArrayToString(res, 0, WHOLE_ARRAY, CP_UTF8);
   if(code != 200 || (StringFind(reply, "\"ok\": true") < 0 && StringFind(reply, "\"ok\":true") < 0))
     {
      if(StringFind(reply, "unknown token") >= 0)
         gStatus = "sync key not found: create a new one in Kivo";
      else
         gStatus = "Kivo said: " + StringSubstr(reply, 0, 120);
      Show();
      return(false);
     }
   gStatus = (hello ? "connected" : "synced") + " at " + TimeToString(TimeLocal(), TIME_MINUTES);
   Show();
   return(true);
  }


// Posts a JSON body to Kivo. Returns the reply text, or "" on failure.
string Post(string url, string body)
  {
   char data[];
   int n = StringToCharArray(body, data, 0, WHOLE_ARRAY, CP_UTF8);
   if(n > 0) ArrayResize(data, n - 1);
   char res[];
   string resHeaders;
   string headers = "Content-Type: application/json\r\napikey: " + KIVO_KEY + "\r\nAuthorization: Bearer " + KIVO_KEY + "\r\n";
   ResetLastError();
   int code = WebRequest("POST", url, headers, 15000, data, res, resHeaders);
   if(code != 200) return("");
   return(CharArrayToString(res, 0, WHOLE_ARRAY, CP_UTF8));
  }

// Sends balance, equity and open positions so Kivo can show live limits.
void PushStatus()
  {
   string login = IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN));
   double floating = 0;
   string pos = "";
   int total = PositionsTotal(), sent = 0;
   for(int i = 0; i < total; i++)
     {
      ulong t = PositionGetTicket(i);
      if(t == 0 || !PositionSelectByTicket(t)) continue;
      double pr = PositionGetDouble(POSITION_PROFIT) + PositionGetDouble(POSITION_SWAP);
      floating += pr;
      if(sent >= 30) continue;
      string sym = PositionGetString(POSITION_SYMBOL);
      int dg = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
      if(dg <= 0) dg = 5;
      pos += (sent > 0 ? "," : "") + "{\"symbol\":\"" + Esc(sym) + "\""
           + ",\"side\":\"" + (PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? "buy" : "sell") + "\""
           + ",\"volume\":" + Num(PositionGetDouble(POSITION_VOLUME), 2)
           + ",\"open_price\":" + Num(PositionGetDouble(POSITION_PRICE_OPEN), dg)
           + ",\"price\":" + Num(PositionGetDouble(POSITION_PRICE_CURRENT), dg)
           + ",\"sl\":" + Num(PositionGetDouble(POSITION_SL), dg)
           + ",\"tp\":" + Num(PositionGetDouble(POSITION_TP), dg)
           + ",\"profit\":" + Num(pr, 2)
           + ",\"open_time\":\"" + TimeToString((datetime)PositionGetInteger(POSITION_TIME), TIME_DATE | TIME_MINUTES) + "\"}";
      sent++;
     }
   string st = "{\"login\":\"" + login + "\""
             + ",\"currency\":\"" + Esc(AccountInfoString(ACCOUNT_CURRENCY)) + "\""
             + ",\"balance\":" + Num(AccountInfoDouble(ACCOUNT_BALANCE), 2)
             + ",\"equity\":" + Num(AccountInfoDouble(ACCOUNT_EQUITY), 2)
             + ",\"floating\":" + Num(floating, 2)
             + ",\"open_count\":" + IntegerToString(total)
             + ",\"server_time\":\"" + TimeToString(NowServer(), TIME_DATE | TIME_SECONDS) + "\""
             + ",\"positions\":[" + pos + "]}";
   Post(KIVO_STATUS_URL, "{\"p_token\":\"" + Esc(gKey) + "\",\"p_status\":" + st + "}");
  }

void Sync()
  {
   datetime now = NowServer();
   if(!HistorySelect(gMark - 120, now + 86400)) return;
   int total = HistoryDealsTotal();
   ulong pids[];
   int np = 0;
   for(int i = 0; i < total; i++)
     {
      ulong t = HistoryDealGetTicket(i);
      if(t == 0) continue;
      long entry = HistoryDealGetInteger(t, DEAL_ENTRY);
      long type  = HistoryDealGetInteger(t, DEAL_TYPE);
      if(type != DEAL_TYPE_BUY && type != DEAL_TYPE_SELL) continue;
      if(entry != DEAL_ENTRY_OUT && entry != DEAL_ENTRY_OUT_BY && entry != DEAL_ENTRY_INOUT) continue;
      if((datetime)HistoryDealGetInteger(t, DEAL_TIME) <= gMark) continue;
      ulong pid = (ulong)HistoryDealGetInteger(t, DEAL_POSITION_ID);
      bool seen = false;
      for(int k = 0; k < np; k++) if(pids[k] == pid) { seen = true; break; }
      if(!seen) { ArrayResize(pids, np + 1); pids[np++] = pid; }
     }
   if(np == 0) { gStatus = "watching for closed trades"; Show(); return; }

   string items = "";
   int count = 0;
   datetime newest = gMark;
   string login = IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN));
   for(int p = 0; p < np; p++)
     {
      if(PositionSelectByTicket(pids[p])) continue;          // still partly open: send when fully closed
      if(!HistorySelectByPosition(pids[p])) continue;
      int nd = HistoryDealsTotal();
      string sym = "", side = "";
      datetime tOpen = 0, tClose = 0;
      double vIn = 0, pxIn = 0, vOut = 0, pxOut = 0, profit = 0, swap = 0, comm = 0, fee = 0, sl = 0, tp = 0;
      for(int d = 0; d < nd; d++)
        {
         ulong t = HistoryDealGetTicket(d);
         if(t == 0) continue;
         long type  = HistoryDealGetInteger(t, DEAL_TYPE);
         if(type != DEAL_TYPE_BUY && type != DEAL_TYPE_SELL) continue;
         long entry = HistoryDealGetInteger(t, DEAL_ENTRY);
         double vol = HistoryDealGetDouble(t, DEAL_VOLUME);
         double px  = HistoryDealGetDouble(t, DEAL_PRICE);
         datetime tm = (datetime)HistoryDealGetInteger(t, DEAL_TIME);
         sym = HistoryDealGetString(t, DEAL_SYMBOL);
         comm += HistoryDealGetDouble(t, DEAL_COMMISSION);
         fee  += HistoryDealGetDouble(t, DEAL_FEE);
         swap += HistoryDealGetDouble(t, DEAL_SWAP);
         profit += HistoryDealGetDouble(t, DEAL_PROFIT);
         double dsl = HistoryDealGetDouble(t, DEAL_SL), dtp = HistoryDealGetDouble(t, DEAL_TP);
         if(dsl > 0) sl = dsl;
         if(dtp > 0) tp = dtp;
         if(entry == DEAL_ENTRY_IN)
           {
            if(tOpen == 0 || tm < tOpen) tOpen = tm;
            if(side == "") side = (type == DEAL_TYPE_BUY) ? "buy" : "sell";
            pxIn += px * vol; vIn += vol;
           }
         else
           {
            if(tm > tClose) tClose = tm;
            pxOut += px * vol; vOut += vol;
           }
        }
      if(vIn <= 0 || vOut <= 0 || tClose == 0) continue;
      int dg = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
      if(dg <= 0) dg = 5;
      string it = "{\"ticket\":\"" + login + "-" + IntegerToString((long)pids[p]) + "\""
                + ",\"login\":\"" + login + "\""
                + ",\"symbol\":\"" + Esc(sym) + "\""
                + ",\"side\":\"" + side + "\""
                + ",\"volume\":" + Num(vIn, 2)
                + ",\"open_time\":\"" + TimeToString(tOpen, TIME_DATE | TIME_MINUTES) + "\""
                + ",\"close_time\":\"" + TimeToString(tClose, TIME_DATE | TIME_MINUTES) + "\""
                + ",\"open_price\":" + Num(pxIn / vIn, dg)
                + ",\"close_price\":" + Num(pxOut / vOut, dg)
                + ",\"sl\":" + Num(sl, dg)
                + ",\"tp\":" + Num(tp, dg)
                + ",\"profit\":" + Num(profit, 2)
                + ",\"swap\":" + Num(swap, 2)
                + ",\"commission\":" + Num(comm, 2)
                + ",\"fee\":" + Num(fee, 2) + "}";
      items += (count > 0 ? "," : "") + it;
      count++;
      if(tClose > newest) newest = tClose;
      if(count >= 100)
        {
         if(!Push(items, false)) return;
         gSent += count; items = ""; count = 0;
        }
     }
   if(count > 0)
     {
      if(!Push(items, false)) return;
      gSent += count;
     }
   gMark = newest;
   GlobalVariableSet(gVar, (double)gMark);
   Show();
  }
//+------------------------------------------------------------------+
