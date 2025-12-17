from experta import *
import tkinter as tk
from tkinter import ttk, messagebox

class LinuxDistroFacts(Fact):
    """Facts about user preferences for Linux distro recommendation"""
    pass

class LinuxRecommender(KnowledgeEngine):
    """Expert system for recommending Linux distributions"""

    @Rule(LinuxDistroFacts(experience='новичок', interface_preference='современный', pc_performance='мощный'))
    def novice_modern_powerful(self):
        self.declare(LinuxDistroFacts(recommendations={'elementary OS': 1}))

    @Rule(LinuxDistroFacts(experience='новичок', interface_preference='современный', pc_performance=MATCH.pc_perf),
          TEST(lambda pc_perf: pc_perf in ['старый', 'слабый']))
    def novice_modern_old(self):
        self.declare(LinuxDistroFacts(recommendations={'Linux Mint': 1}))

    @Rule(LinuxDistroFacts(experience='новичок', interface_preference='легковесный', pc_performance='мощный'))
    def novice_lightweight_powerful(self):
        self.declare(LinuxDistroFacts(recommendations={'Zorin OS': 1}))

    @Rule(LinuxDistroFacts(experience='новичок', interface_preference='легковесный', pc_performance=MATCH.pc_perf),
          TEST(lambda pc_perf: pc_perf in ['старый', 'слабый']))
    def novice_lightweight_old(self):
        self.declare(LinuxDistroFacts(recommendations={'Linux Mint': 1}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='возрождение старого пк'))
    def beginner_revive_old_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Lubuntu': 1, 'MX Linux': 2}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='разработка', stability_preference='стабильность'))
    def beginner_development_stable(self):
        self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1, 'Pop!_OS': 2}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='разработка', stability_preference='передовой край'))
    def beginner_development_bleeding_edge(self):
        self.declare(LinuxDistroFacts(recommendations={'Manjaro': 1}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='разработка', stability_preference='баланс'))
    def beginner_development_balanced(self):
        self.declare(LinuxDistroFacts(recommendations={'Fedora': 1}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='повседневное', interface_preference='современный', pc_performance='современный'))
    def beginner_daily_modern_modern_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Fedora': 1, 'Manjaro': 2}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='повседневное', interface_preference='современный', pc_performance='игровой'))
    def beginner_daily_modern_gaming_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Manjaro': 1}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='повседневное', interface_preference='современный', pc_performance='ноутбук'))
    def beginner_daily_modern_laptop(self):
        self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='повседневное', interface_preference='современный', pc_performance='слабый'))
    def beginner_daily_modern_weak_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Lubuntu': 1}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='повседневное', interface_preference='легковесный', pc_performance='слабый'))
    def beginner_daily_lightweight_weak_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Lubuntu': 1}))

    @Rule(LinuxDistroFacts(experience='начинающий', usage_goal='повседневное', interface_preference='легковесный', pc_performance=MATCH.pc_perf),
          TEST(lambda pc_perf: pc_perf in ['современный', 'игровой']))
    def beginner_daily_lightweight_powerful_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Pop!_OS': 1}))

    @Rule(LinuxDistroFacts(experience='опытный', usage_goal='возрождение старого пк'))
    def experienced_revive_old_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Lubuntu': 1, 'MX Linux': 2}))

    @Rule(LinuxDistroFacts(experience='опытный', usage_goal='сервер'))
    def experienced_server(self):
        self.declare(LinuxDistroFacts(recommendations={'OpenSUSE': 1}))

    @Rule(LinuxDistroFacts(experience='опытный', usage_goal='разработка', stability_preference='стабильность'))
    def experienced_development_stable(self):
        self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1, 'Pop!_OS': 2}))

    @Rule(LinuxDistroFacts(experience='опытный', usage_goal='разработка', stability_preference='передовой край'))
    def experienced_development_bleeding_edge(self):
        self.declare(LinuxDistroFacts(recommendations={'Manjaro': 1}))

    @Rule(LinuxDistroFacts(experience='опытный', usage_goal='повседневное', pc_performance=MATCH.pc_perf),
          TEST(lambda pc_perf: pc_perf in ['современный', 'игровой']))
    def experienced_daily_powerful_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Manjaro': 1}))

    @Rule(LinuxDistroFacts(experience='опытный', usage_goal='повседневное', pc_performance='современный'))
    def experienced_daily_modern_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Fedora': 1}))

    @Rule(LinuxDistroFacts(experience='опытный', usage_goal='повседневное', pc_performance='слабый'))
    def experienced_daily_weak_pc(self):
        self.declare(LinuxDistroFacts(recommendations={'Lubuntu': 1}))

    @Rule(LinuxDistroFacts(experience='опытный', usage_goal='повседневное', pc_performance='ноутбук'))
    def experienced_daily_laptop(self):
        self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1}))

    @Rule(LinuxDistroFacts(experience=MATCH.exp, usage_goal='enterprise'),
          TEST(lambda exp: exp in ['системный администратор', 'разработчик', 'специалист информационной безопасности']))
    def professional_enterprise(self):
        self.declare(LinuxDistroFacts(recommendations={'AlmaLinux': 1}))

    @Rule(LinuxDistroFacts(experience=MATCH.exp, usage_goal=MATCH.goal),
          TEST(lambda exp: exp in ['системный администратор', 'разработчик', 'специалист информационной безопасности']),
          TEST(lambda goal: goal in ['пентестинг', 'безопасность']))
    def professional_security_testing(self):
        self.declare(LinuxDistroFacts(recommendations={'Kali Linux': 1}))

    @Rule(LinuxDistroFacts(experience=MATCH.exp, usage_goal='сервер', stability_preference='стабильность'),
          TEST(lambda exp: exp in ['системный администратор', 'разработчик', 'специалист информационной безопасности']))
    def professional_server_stable(self):
        self.declare(LinuxDistroFacts(recommendations={'AlmaLinux': 1}))

    @Rule(LinuxDistroFacts(experience=MATCH.exp, usage_goal='сервер', stability_preference=MATCH.stab),
          TEST(lambda exp: exp in ['системный администратор', 'разработчик', 'специалист информационной безопасности']),
          TEST(lambda stab: stab in ['баланс', 'передовой край']))
    def professional_server_balanced_bleeding(self):
        self.declare(LinuxDistroFacts(recommendations={'OpenSUSE': 1}))

    @Rule(LinuxDistroFacts(experience=MATCH.exp, usage_goal='разработка', stability_preference='стабильность'),
          TEST(lambda exp: exp in ['системный администратор', 'разработчик', 'специалист информационной безопасности']))
    def professional_development_stable(self):
        self.declare(LinuxDistroFacts(recommendations={'Pop!_OS': 1}))

    @Rule(LinuxDistroFacts(experience=MATCH.exp, usage_goal='разработка', stability_preference='баланс'),
          TEST(lambda exp: exp in ['системный администратор', 'разработчик', 'специалист информационной безопасности']))
    def professional_development_balanced(self):
        self.declare(LinuxDistroFacts(recommendations={'OpenSUSE': 1}))

    @Rule(LinuxDistroFacts(experience=MATCH.exp, usage_goal='разработка', stability_preference='передовой край'),
          TEST(lambda exp: exp in ['системный администратор', 'разработчик', 'специалист информационной безопасности']))
    def professional_development_bleeding_edge(self):
        self.declare(LinuxDistroFacts(recommendations={'Arch Linux': 1}))

    @Rule(LinuxDistroFacts(usage_goal='пентестинг'))
    def fallback_pentesting(self):
        existing_recs = {}
        for fact_id in self.facts:
            fact = self.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                existing_recs.update(fact['recommendations'])

        if 'Kali Linux' not in existing_recs:
            self.declare(LinuxDistroFacts(recommendations={'Kali Linux': 1}))

    @Rule(LinuxDistroFacts(usage_goal='enterprise'))
    def fallback_enterprise(self):
        existing_recs = {}
        for fact_id in self.facts:
            fact = self.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                existing_recs.update(fact['recommendations'])

        if 'AlmaLinux' not in existing_recs:
            self.declare(LinuxDistroFacts(recommendations={'AlmaLinux': 1}))

    @Rule(LinuxDistroFacts(usage_goal='сервер'))
    def fallback_server(self):
        existing_recs = {}
        for fact_id in self.facts:
            fact = self.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                existing_recs.update(fact['recommendations'])

        if 'OpenSUSE' not in existing_recs:
            self.declare(LinuxDistroFacts(recommendations={'OpenSUSE': 1}))

    @Rule(LinuxDistroFacts(usage_goal='разработка'))
    def fallback_development(self):
        existing_recs = {}
        for fact_id in self.facts:
            fact = self.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                existing_recs.update(fact['recommendations'])

        if 'Ubuntu' not in existing_recs:
            self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1}))

    @Rule(LinuxDistroFacts(pc_performance='слабый'))
    def fallback_weak_pc(self):
        existing_recs = {}
        for fact_id in self.facts:
            fact = self.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                existing_recs.update(fact['recommendations'])

        if 'Lubuntu' not in existing_recs:
            self.declare(LinuxDistroFacts(recommendations={'Lubuntu': 1}))

    @Rule(LinuxDistroFacts(pc_performance='мощный'))
    def fallback_powerful_pc(self):
        existing_recs = {}
        for fact_id in self.facts:
            fact = self.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                existing_recs.update(fact['recommendations'])

        if 'Manjaro' not in existing_recs:
            self.declare(LinuxDistroFacts(recommendations={'Manjaro': 1}))

    @Rule(LinuxDistroFacts(experience=MATCH.exp),
          TEST(lambda exp: exp in ['начинающий', 'опытный']))
    def fallback_beginner_intermediate(self):
        
        existing_recs = {}
        for fact_id in self.facts:
            fact = self.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                existing_recs.update(fact['recommendations'])

        if not existing_recs:
            self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1, 'Fedora': 2}))

    @Rule(LinuxDistroFacts(), salience=-100)  
    def final_fallback_all_users(self):
        existing_recs = {}
        for fact_id in self.facts:
            fact = self.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                existing_recs.update(fact['recommendations'])

        if not existing_recs:
            user_fact = None
            for fact_id in self.facts:
                fact = self.facts[fact_id]
                if 'experience' in fact:
                    user_fact = fact
                    break

            if user_fact:
                experience = user_fact['experience']
                if experience in ['новичок', 'начинающий']:
                    self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1, 'Linux Mint': 2, 'elementary OS': 3}))
                elif experience == 'опытный':
                    self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1, 'Fedora': 2, 'Manjaro': 3}))
                else:  
                    self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1, 'Fedora': 2, 'Pop!_OS': 3}))
            else:
                self.declare(LinuxDistroFacts(recommendations={'Ubuntu': 1, 'Fedora': 2, 'Linux Mint': 3}))

def get_user_input():
    """Collect user input through GUI"""
    root = tk.Tk()
    root.title("Рекомендатель дистрибутивов Linux")
    root.geometry("500x600")

    experience_var = tk.StringVar()
    interface_pref_var = tk.StringVar()
    pc_perf_var = tk.StringVar()
    usage_goal_var = tk.StringVar()
    stability_pref_var = tk.StringVar()

    ttk.Label(root, text="Ваш уровень опыта работы с Linux:", font=('Arial', 12, 'bold')).pack(pady=10)
    experience_frame = ttk.Frame(root)
    experience_frame.pack(pady=5)

    ttk.Radiobutton(experience_frame, text="Новичок", variable=experience_var, value="новичок").pack(anchor=tk.W)
    ttk.Radiobutton(experience_frame, text="Начинающий", variable=experience_var, value="начинающий").pack(anchor=tk.W)
    ttk.Radiobutton(experience_frame, text="Опытный", variable=experience_var, value="опытный").pack(anchor=tk.W)
    ttk.Radiobutton(experience_frame, text="Системный администратор/Разработчик/Специалист ИБ",
                   variable=experience_var, value="профессионал").pack(anchor=tk.W)

    ttk.Label(root, text="Основная цель использования:", font=('Arial', 12, 'bold')).pack(pady=10)
    goal_frame = ttk.Frame(root)
    goal_frame.pack(pady=5)

    ttk.Radiobutton(goal_frame, text="Возрождение старого ПК", variable=usage_goal_var, value="возрождение старого пк").pack(anchor=tk.W)
    ttk.Radiobutton(goal_frame, text="Разработка программного обеспечения", variable=usage_goal_var, value="разработка").pack(anchor=tk.W)
    ttk.Radiobutton(goal_frame, text="Повседневное использование", variable=usage_goal_var, value="повседневное").pack(anchor=tk.W)
    ttk.Radiobutton(goal_frame, text="Сервер", variable=usage_goal_var, value="сервер").pack(anchor=tk.W)
    ttk.Radiobutton(goal_frame, text="Enterprise", variable=usage_goal_var, value="enterprise").pack(anchor=tk.W)
    ttk.Radiobutton(goal_frame, text="Пентестинг/Безопасность", variable=usage_goal_var, value="пентестинг").pack(anchor=tk.W)

    ttk.Label(root, text="Предпочтения по интерфейсу:", font=('Arial', 12, 'bold')).pack(pady=10)
    interface_frame = ttk.Frame(root)
    interface_frame.pack(pady=5)

    ttk.Radiobutton(interface_frame, text="Современный", variable=interface_pref_var, value="современный").pack(anchor=tk.W)
    ttk.Radiobutton(interface_frame, text="Легковесный", variable=interface_pref_var, value="легковесный").pack(anchor=tk.W)

    ttk.Label(root, text="Производительность вашего ПК:", font=('Arial', 12, 'bold')).pack(pady=10)
    perf_frame = ttk.Frame(root)
    perf_frame.pack(pady=5)

    ttk.Radiobutton(perf_frame, text="Мощный/Игровой", variable=pc_perf_var, value="мощный").pack(anchor=tk.W)
    ttk.Radiobutton(perf_frame, text="Современный", variable=pc_perf_var, value="современный").pack(anchor=tk.W)
    ttk.Radiobutton(perf_frame, text="Ноутбук", variable=pc_perf_var, value="ноутбук").pack(anchor=tk.W)
    ttk.Radiobutton(perf_frame, text="Старый/Слабый", variable=pc_perf_var, value="слабый").pack(anchor=tk.W)

    ttk.Label(root, text="Предпочтения по стабильности:", font=('Arial', 12, 'bold')).pack(pady=10)
    stability_frame = ttk.Frame(root)
    stability_frame.pack(pady=5)

    ttk.Radiobutton(stability_frame, text="Стабильность", variable=stability_pref_var, value="стабильность").pack(anchor=tk.W)
    ttk.Radiobutton(stability_frame, text="Баланс", variable=stability_pref_var, value="баланс").pack(anchor=tk.W)
    ttk.Radiobutton(stability_frame, text="Передовой край", variable=stability_pref_var, value="передовой край").pack(anchor=tk.W)

    result_label = ttk.Label(root, text="", font=('Arial', 10))
    result_label.pack(pady=20)

    def get_recommendation():
        experience = experience_var.get()
        interface_pref = interface_pref_var.get()
        pc_perf = pc_perf_var.get()
        usage_goal = usage_goal_var.get()
        stability_pref = stability_pref_var.get()

        if experience == "профессионал":
            experience = "системный администратор"  

        engine = LinuxRecommender()
        engine.reset()

        facts_dict = {}
        if experience:
            facts_dict['experience'] = experience
        if interface_pref:
            facts_dict['interface_preference'] = interface_pref
        if pc_perf:
            facts_dict['pc_performance'] = pc_perf
        if usage_goal:
            facts_dict['usage_goal'] = usage_goal
        if stability_pref:
            facts_dict['stability_preference'] = stability_pref

        if facts_dict:
            engine.declare(LinuxDistroFacts(**facts_dict))
            engine.run()

            recommendations = {}
            for fact_id in engine.facts:
                fact = engine.facts[fact_id]
                if 'recommendations' in fact and fact['recommendations']:
                    recommendations.update(fact['recommendations'])

            if recommendations:
                sorted_recs = sorted(recommendations.items(), key=lambda x: x[1])
                result_text = "Рекомендуемые дистрибутивы Linux:\n\n"
                for distro, priority in sorted_recs:
                    result_text += f"{priority}. {distro}\n"
                result_label.config(text=result_text)
            else:
                result_label.config(text="К сожалению, не найдено подходящих рекомендаций для ваших критериев.\n\nПожалуйста, проверьте введенные данные.")
        else:
            messagebox.showwarning("Предупреждение", "Пожалуйста, ответьте на все вопросы.")

    ttk.Button(root, text="Получить рекомендацию", command=get_recommendation).pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    get_user_input()
