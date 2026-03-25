import telebot
from interpreter import interpreter

# 1. 텔레그램 토큰 설정 (BotFather에게 받은 토큰으로 교체하세요)
TOKEN = '8526360519:AAEYX7faJ9N-W1dKLEvHlLAkfrDOMRz5Bso'
bot = telebot.TeleBot(TOKEN)

# 2. 로컬 Qwen 3 에이전트 설정
interpreter.llm.model = "ollama/qwen3"
interpreter.llm.api_base = "http://127.0.0.1:11434"
interpreter.llm.supports_functions = False

# ⚠️ 묻지 않고 즉시 실행 모드 켜기
interpreter.auto_run = True  

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    bot.reply_to(message, "🤖 지시를 확인했습니다. 내 컴퓨터에서 작업을 수행 중입니다...")
    
    try:
        # 텔레그램 메시지를 AI에게 전달하고 결과 받기
        responses = interpreter.chat(message.text, display=False, stream=False)
        
        # AI가 뱉어낸 텍스트 결과만 모아서 텔레그램으로 전송
        final_reply = ""
        for chunk in responses:
            if chunk.get('role') == 'assistant':
                if 'message' in chunk and chunk['message']:
                    final_reply += chunk['message'] + "\n"
                elif 'content' in chunk and chunk['content'] and isinstance(chunk['content'], str):
                    final_reply += chunk['content'] + "\n"
                    
        if not final_reply.strip():
            final_reply = "✅ 작업 코드가 컴퓨터에서 실행 완료되었습니다. (추가 텍스트 응답 없음)"
            
        bot.reply_to(message, final_reply)
        
    except Exception as e:
        bot.reply_to(message, f"❌ 에러가 발생했습니다: {str(e)}")

print("🟢 텔레그램 봇 서버가 켜졌습니다. 텔레그램 앱에서 봇에게 말을 걸어보세요!")
bot.infinity_polling()
