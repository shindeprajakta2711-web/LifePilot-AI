def generate_response(user_input):

    user_input = user_input.lower()

    if "study" in user_input:
        return "📚 Try the Pomodoro technique: 45 min study + 10 min break."

    elif "health" in user_input:
        return "💪 Maintain sleep, hydration, exercise, and balanced food."

    elif "career" in user_input:
        return "🚀 Build projects, improve skills, and keep learning."

    elif "motivation" in user_input:
        return "🔥 Small daily improvements create big success."

    else:
        return "🤖 I am analyzing your goal. Tell me more about your routine."