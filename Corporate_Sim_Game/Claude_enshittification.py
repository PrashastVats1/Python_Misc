import random
import json
from datetime import datetime

class Employee:
    def __init__(self, name, role="Junior Associate", department="General"):
        self.name = name
        self.role = role
        self.department = department
        self.level = 1
        self.stress = 10
        self.salary = 30000
        self.productivity = 50
        self.achievements = []
        self.days_worked = 0
        self.burnout_count = 0
        self.subscription_tier = "Basic Human"  # NEW: Subscription-based existence
        self.engagement_score = 100  # NEW: Algorithmic engagement tracking
        self.premium_features_lost = 0  # NEW: Track feature degradation
        self.microtransaction_debt = 0  # NEW: Debt from workplace microtransactions
        
    def status(self):
        stress_emoji = "😌" if self.stress < 30 else "😰" if self.stress < 70 else "💀"
        productivity_emoji = "🐌" if self.productivity < 30 else "🚀" if self.productivity > 70 else "⚡"
        tier_emoji = "💎" if "Premium" in self.subscription_tier else "🥉" if "Basic" in self.subscription_tier else "🗑️"
        
        print(f"\n📊 Status Report for {self.name}")
        print(f"🏷️  Role: {self.role}")
        print(f"🏢 Department: {self.department}")
        print(f"📈 Level: {self.level}")
        print(f"💰 Salary: ${self.salary:,}")
        print(f"🧠 Stress: {self.stress}/100 {stress_emoji}")
        print(f"⚡ Productivity: {self.productivity}/100 {productivity_emoji}")
        print(f"📅 Days Survived: {self.days_worked}")
        print(f"🔥 Burnouts: {self.burnout_count}")
        print(f"🎫 Tier: {self.subscription_tier} {tier_emoji}")
        print(f"📱 Engagement Score: {self.engagement_score}/100")
        print(f"💸 Microtransaction Debt: ${self.microtransaction_debt:,}")
        print(f"🔒 Features Lost: {self.premium_features_lost}")
        if self.achievements:
            print(f"🏆 Achievements: {', '.join(self.achievements)}")
        print()

    def work(self):
        base_messages = {
            "Junior Associate": "Stares at computer screen, pretending to understand Excel.",
            "Intern": "Asked to organize the supply closet. Finds three skeletons of previous interns.",
            "Manager": "Schedules a meeting to discuss scheduling more meetings.",
            "Senior Manager": "Writes a 50-page report on why reports are inefficient.",
            "Engineer": "Fixes one bug, creates three more, and calls it 'feature enhancement'.",
            "Senior Engineer": "Implements a solution so complex that only they understand it. Job security achieved.",
            "HR Representative": "Explains why the company pizza party counts as a 'substantial benefit'.",
            "CEO": "Makes a motivational video from their yacht about 'embracing the grind'."
        }
        
        # ENSHITTIFICATION: Work quality depends on subscription tier
        if self.subscription_tier == "Freemium Peasant":
            return f"{self.name} ({self.role}): [FEATURE LOCKED] Please upgrade to Basic Human tier to access 'actual work' functionality. Current activity: Watching mandatory ads between tasks."
        elif self.subscription_tier == "Basic Human":
            return f"{self.name} ({self.role}): {base_messages.get(self.role, base_messages['Junior Associate'])} [Limited to 3 productive thoughts per day - upgrade for unlimited thinking!]"
        elif "Premium" in self.subscription_tier:
            return f"{self.name} ({self.role}): {base_messages.get(self.role, base_messages['Junior Associate'])} [Premium feature: Can work without intrusive productivity notifications every 30 seconds!]"
        else:
            return f"{self.name} ({self.role}): Too important to actually work. Delegates breathing to subordinates."

    def promote(self):
        promotion_paths = {
            "Intern": "Junior Associate",
            "Junior Associate": "Associate",
            "Associate": "Senior Associate", 
            "Senior Associate": "Manager",
            "Manager": "Senior Manager",
            "Senior Manager": "Director",
            "Director": "VP",
            "VP": "Executive Vice President",
            "Executive Vice President": "Chief Something Officer",
            "Chief Something Officer": "CEO"
        }
        
        self.level += 1
        old_role = self.role
        self.role = promotion_paths.get(self.role, f"Level {self.level} Corporate Overlord")
        
        # ENSHITTIFICATION: Promotions now cost money and provide less value
        promotion_fee = random.randint(1000, 5000)
        self.microtransaction_debt += promotion_fee
        salary_increase = random.randint(2000, 8000)  # Reduced from original
        self.salary += salary_increase
        self.stress += random.randint(20, 35)  # Increased stress
        self.productivity -= random.randint(10, 25)  # More productivity loss
        
        enshittified_perks = [
            "a parking spot that requires a monthly $50 'premium location' subscription",
            "access to the water cooler (3 uses per day, $2 per additional sip)",
            "a cubicle expansion pack (+2 inches for only $30/month!)",
            "mandatory 'Leadership Premium+' training every weekend ($200 fee)",
            "the privilege of working weekends (night shift differential: -$5/hour)",
            "a company phone with ads between every call",
            "bathroom access Level 2 (stalls with doors - luxury tier!)",
            "the 'Express Lane' to mandatory overtime",
            "premium air quality in your workspace (oxygen subscription required)"
        ]
        
        print(f"\n🎉 PROMOTION ALERT! 🎉")
        print(f"{self.name} promoted from {old_role} to {self.role}!")
        print(f"Salary increase: ${salary_increase:,}")
        print(f"Promotion processing fee: ${promotion_fee:,} (automatically deducted)")
        print(f"New total salary: ${self.salary:,}")
        print(f"Congratulations! You now get {random.choice(enshittified_perks)}!")
        print("(Terms and conditions apply. Benefits subject to future 'optimization'.)")
        
        # ENSHITTIFICATION: Achievements now have microtransactions
        if self.level == 5:
            self.add_achievement("Middle Management Survivor*")
            print("*Achievement viewing requires Premium Achievement Pack ($9.99)")
        elif self.level == 10:
            self.add_achievement("Corporate Overlord (Trial Version)")
            print("Unlock full 'Corporate Overlord' experience for just $49.99!")

    def give_raise(self):
        # ENSHITTIFICATION: Raises are now "Salary Enhancement Packages"
        base_raise = random.randint(1000, 4000)  # Reduced from original
        processing_fee = int(base_raise * 0.3)  # 30% processing fee
        net_raise = base_raise - processing_fee
        
        self.salary += net_raise
        self.microtransaction_debt += processing_fee
        self.stress += random.randint(15, 25)  # Increased stress
        
        enshittified_catches = [
            "Your health insurance is now 'freemium' - basic coverage included, organs cost extra.",
            "Parking now requires the 'Vehicle Storage Premium' subscription ($80/month).",
            "You're now responsible for the office plants (plant food sold separately).",
            "Mandatory 'Leadership Excellence Training' subscription auto-enrolled ($50/month).",
            "Your desk is now 'hot-desking' - reserve your workspace daily for $10.",
            "Coffee machine access requires 'Caffeine Plus' membership ($25/month).",
            "Bathroom breaks limited to 3 per day (premium unlimited package available).",
            "Email service downgraded to 'basic' - send only 10 emails per day without ads."
        ]
        
        print(f"\n💰 SALARY ENHANCEMENT PACKAGE! 💰")
        print(f"{self.name} received a ${base_raise:,} raise!")
        print(f"Processing and convenience fee: ${processing_fee:,}")
        print(f"Net salary increase: ${net_raise:,}")
        print(f"New salary: ${self.salary:,}")
        print(f"However: {random.choice(enshittified_catches)}")
        print("(All fees are non-refundable and subject to change without notice)")

    def recognize(self):
        # ENSHITTIFICATION: Recognition is now part of engagement algorithm
        self.stress += random.randint(15, 30)
        self.engagement_score -= random.randint(5, 15)  # Recognition paradoxically reduces engagement
        
        enshittified_recognitions = [
            "Employee of the Month (sponsored by MegaCorp - your data will be shared with 847 partners)",
            "Team Player Pro+ Award (you now do everyone's work, plus watch mandatory appreciation ads)",
            "Innovation Champion (Beta) - your ideas become company IP, you get a $5 gift card",
            "Culture Carrier Premium - mandatory enthusiasm monitoring via facial recognition software",
            "Synergy Superstar (Trial) - unlock the full corporate buzzword dictionary for $19.99/month",
            "Productivity Hero - congratulations! Your workload just doubled to 'optimize synergies'",
            "Excellence Ambassador - you're now required to recruit 5 friends to join the company"
        ]
        
        recognition = random.choice(enshittified_recognitions)
        print(f"\n🏆 RECOGNITION ALERT! 🏆")
        print(f"{self.name} has been awarded: {recognition}!")
        print(f"Engagement score decreased due to 'algorithm optimization'")
        print("(Click here to boost your engagement score - starting at just $9.99!)")
        
        if "Employee of the Month" in recognition:
            self.add_achievement("Reluctant Data Product")

    def take_vacation(self):
        if self.stress > 20:
            # ENSHITTIFICATION: Vacation is now a subscription service
            vacation_base_cost = random.randint(2000, 4000)
            platform_fee = int(vacation_base_cost * 0.2)
            convenience_fee = int(vacation_base_cost * 0.15)
            total_cost = vacation_base_cost + platform_fee + convenience_fee
            
            self.stress -= random.randint(10, 20)  # Reduced stress relief
            self.microtransaction_debt += total_cost
            
            enshittified_vacation_experiences = [
                "Vacation app crashed 6 times, had to watch ads to submit time-off request",
                "Boss sent 47 'urgent' notifications through the mandatory WorkLife+ app",
                "Returned to find your desk converted to a 'flexible workspace' (standing only)",
                "Your projects were 'optimized' by the new AI assistant (everything's broken)",
                "HR 'mistakenly' enrolled you in 12 premium productivity courses while away",
                "Vacation photos were automatically uploaded to company social media (terms of service)",
                "Your replacement was an unpaid intern who sold your office supplies",
                "Came back to find your computer infected with 'productivity enhancement' malware"
            ]
            
            print(f"\n🏖️ VACATION-AS-A-SERVICE REPORT 🏖️")
            print(f"{self.name} used our premium vacation platform!")
            print(f"Base vacation fee: ${vacation_base_cost:,}")
            print(f"Platform processing fee: ${platform_fee:,}")
            print(f"Convenience charge: ${convenience_fee:,}")
            print(f"Total cost: ${total_cost:,}")
            print(f"But: {random.choice(enshittified_vacation_experiences)}")
            print("(Vacation satisfaction guaranteed* - *satisfaction not actually guaranteed)")
        else:
            print(f"{self.name} doesn't qualify for vacation services.")
            print("Try our new 'Stress-as-a-Service' to boost your burnout metrics!")
            print("(Only $29.99 for the basic anxiety package)")

    def burnout(self):
        self.burnout_count += 1
        self.stress = 5
        self.role = "Intern"
        self.level = 1
        self.salary = 20000  # Reduced from original
        self.productivity = 20  # Reduced from original
        self.subscription_tier = "Freemium Peasant"  # Downgraded tier
        self.engagement_score = 10
        self.premium_features_lost += random.randint(3, 8)
        
        # ENSHITTIFICATION: Burnout recovery is monetized
        recovery_package_cost = random.randint(5000, 15000)
        self.microtransaction_debt += recovery_package_cost
        
        self.add_achievement("Burnout Survivor (Freemium)")
        
        print(f"\n🔥 BURNOUT EVENT! 🔥")
        print(f"{self.name} has experienced complete burnout!")
        print("You've been enrolled in our 'Career Reset Premium' program!")
        print(f"Program fee: ${recovery_package_cost:,} (auto-charged)")
        print("You're now an Intern-as-a-Service in our gig economy division!")
        print("(Previous experience and skills sold separately)")

    def enshittify_tier(self):
        """Degrade employee subscription tier - core enshittification mechanic"""
        tiers = ["Premium Human Plus", "Premium Human", "Basic Human", "Freemium Peasant"]
        current_index = tiers.index(self.subscription_tier) if self.subscription_tier in tiers else len(tiers) - 1
        
        if current_index < len(tiers) - 1:
            self.subscription_tier = tiers[current_index + 1]
            self.premium_features_lost += random.randint(2, 5)
            self.productivity -= random.randint(10, 20)
            degradation_fee = random.randint(500, 2000)
            self.microtransaction_debt += degradation_fee
            
            print(f"\n📉 TIER OPTIMIZATION ALERT!")
            print(f"{self.name} has been 'optimized' to {self.subscription_tier}!")
            print(f"Optimization processing fee: ${degradation_fee:,}")
            print("Don't worry - you can upgrade back anytime! (Premium upgrade starts at $199.99)")

    def add_achievement(self, achievement):
        if achievement not in self.achievements:
            self.achievements.append(achievement)
            viewing_fee = random.randint(5, 25)
            self.microtransaction_debt += viewing_fee
            print(f"🏆 Achievement Unlocked: {achievement}!")
            print(f"Achievement viewing fee: ${viewing_fee} (auto-charged)")

    def to_dict(self):
        return {
            "name": self.name,
            "role": self.role,
            "department": self.department,
            "level": self.level,
            "stress": self.stress,
            "salary": self.salary,
            "productivity": self.productivity,
            "achievements": self.achievements,
            "days_worked": self.days_worked,
            "burnout_count": self.burnout_count,
            "subscription_tier": self.subscription_tier,
            "engagement_score": self.engagement_score,
            "premium_features_lost": self.premium_features_lost,
            "microtransaction_debt": self.microtransaction_debt
        }

    @classmethod
    def from_dict(cls, data):
        emp = cls(data["name"], data["role"], data["department"])
        emp.level = data.get("level", 1)
        emp.stress = data.get("stress", 10)
        emp.salary = data.get("salary", 30000)
        emp.productivity = data.get("productivity", 50)
        emp.achievements = data.get("achievements", [])
        emp.days_worked = data.get("days_worked", 0)
        emp.burnout_count = data.get("burnout_count", 0)
        emp.subscription_tier = data.get("subscription_tier", "Basic Human")
        emp.engagement_score = data.get("engagement_score", 100)
        emp.premium_features_lost = data.get("premium_features_lost", 0)
        emp.microtransaction_debt = data.get("microtransaction_debt", 0)
        return emp

class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []
        self.morale = 50
        self.efficiency = 50
        self.budget = 100000
        self.subscription_tier = "Enterprise Basic"  # NEW: Department tiers
        self.platform_fees = 0  # NEW: Accumulated platform fees
        self.feature_degradation_level = 0  # NEW: How enshittified the department is

    def add_employee(self, employee):
        # ENSHITTIFICATION: Adding employees now costs money
        onboarding_fee = random.randint(500, 2000)
        platform_fee = int(onboarding_fee * 0.3)
        self.platform_fees += onboarding_fee + platform_fee
        
        employee.department = self.name
        self.employees.append(employee)
        self.update_stats()
        
        print(f"\n💸 Employee onboarding fees:")
        print(f"Base fee: ${onboarding_fee:,}")
        print(f"Platform fee: ${platform_fee:,}")
        print(f"Total charged to department: ${onboarding_fee + platform_fee:,}")

    def remove_employee(self, employee):
        if employee in self.employees:
            # ENSHITTIFICATION: Even firing costs money now
            termination_fee = random.randint(1000, 3000)
            self.platform_fees += termination_fee
            self.employees.remove(employee)
            self.update_stats()
            
            print(f"Employee termination processing fee: ${termination_fee:,}")
            print("(Because saying goodbye shouldn't be free!)")

    def update_stats(self):
        if not self.employees:
            self.morale = 0
            self.efficiency = 0
            return
            
        avg_stress = sum(emp.stress for emp in self.employees) / len(self.employees)
        avg_productivity = sum(emp.productivity for emp in self.employees) / len(self.employees)
        avg_engagement = sum(emp.engagement_score for emp in self.employees) / len(self.employees)
        
        # ENSHITTIFICATION: Stats affected by subscription tier and degradation
        tier_multiplier = 1.0
        if self.subscription_tier == "Enterprise Basic":
            tier_multiplier = 0.8
        elif self.subscription_tier == "Freemium Department":
            tier_multiplier = 0.5
        
        degradation_penalty = self.feature_degradation_level * 5
        
        self.morale = max(0, (100 - avg_stress) * tier_multiplier - degradation_penalty)
        self.efficiency = max(0, (avg_productivity + avg_engagement) / 2 * tier_multiplier - degradation_penalty)

    def enshittify_department(self):
        """Department-level enshittification"""
        self.feature_degradation_level += 1
        degradation_fee = random.randint(2000, 8000)
        self.platform_fees += degradation_fee
        
        if self.subscription_tier == "Enterprise Premium":
            self.subscription_tier = "Enterprise Basic"
        elif self.subscription_tier == "Enterprise Basic":
            self.subscription_tier = "Freemium Department"
        
        degradation_events = [
            "Department coffee machine now requires individual payment per cup",
            "Meeting rooms converted to 'premium spaces' - book with credit card",
            "Department WiFi throttled to dial-up speeds (upgrade available)",
            "Shared printers now charge per page (double-sided costs extra)",
            "Air conditioning becomes 'climate-as-a-service' ($5/degree/hour)",
            "Department bathroom access requires key card subscription",
            "Office lighting switched to coin-operated fixtures"
        ]
        
        print(f"\n🏢 DEPARTMENT OPTIMIZATION: {self.name}")
        print(f"New tier: {self.subscription_tier}")
        print(f"Optimization fee: ${degradation_fee:,}")
        print(f"Enhancement: {random.choice(degradation_events)}")

    def status(self):
        morale_emoji = "😊" if self.morale > 70 else "😐" if self.morale > 30 else "😢"
        efficiency_emoji = "🚀" if self.efficiency > 70 else "⚡" if self.efficiency > 30 else "🐌"
        tier_emoji = "💎" if "Premium" in self.subscription_tier else "🥉" if "Basic" in self.subscription_tier else "🗑️"
        
        print(f"\n🏢 {self.name} Department Status")
        print(f"👥 Employees: {len(self.employees)}")
        print(f"😊 Morale: {self.morale:.1f}/100 {morale_emoji}")
        print(f"⚡ Efficiency: {self.efficiency:.1f}/100 {efficiency_emoji}")
        print(f"💰 Budget: ${self.budget:,}")
        print(f"🎫 Tier: {self.subscription_tier} {tier_emoji}")
        print(f"💸 Platform Fees: ${self.platform_fees:,}")
        print(f"📉 Degradation Level: {self.feature_degradation_level}")

class Company:
    def __init__(self, name="Enshittification Industries"):
        self.name = name
        self.day = 1
        self.quarter = 1
        self.year = 2024
        self.departments = {
            "IT": Department("IT"),
            "HR": Department("HR"), 
            "Marketing": Department("Marketing"),
            "Finance": Department("Finance"),
            "Operations": Department("Operations")
        }
        self.total_revenue = 0
        self.lawsuits = 0
        self.enshittification_level = 1  # NEW: Company-wide enshittification metric
        self.platform_fees_collected = 0  # NEW: Total extraction from users
        self.user_retention_rate = 95  # NEW: Starts high, degrades over time
        self.premium_conversion_rate = 5  # NEW: Percentage paying for features
        
    def get_all_employees(self):
        employees = []
        for dept in self.departments.values():
            employees.extend(dept.employees)
        return employees

    def random_event(self):
        enshittified_events = [
            ("☕ Coffee machine replaced with 'Beverage-as-a-Service' platform. $3 per cup, ads between sips.", 
             lambda: self.affect_all_employees("stress", 15)),
            
            ("🤖 AI 'optimization' replaces bathroom doors with premium access turnstiles ($2 per entry).",
             lambda: self.enshittify_all_departments()),
            
            ("📧 Email system updated: 5 emails/day free, watch 30-second ad for each additional email.",
             lambda: self.affect_all_employees("productivity", -20)),
            
            ("🎉 'Mandatory Fun Friday' is now a premium subscription service ($25/month to participate).",
             lambda: self.affect_all_employees("engagement_score", -15)),
            
            ("💰 Office supplies converted to vending machine model. Pens: $2, Paper: $1/sheet.",
             lambda: self.charge_all_employees_fees(500)),
            
            ("🏢 Building WiFi replaced with tiered data plans. Basic humans get 56k speeds.",
             lambda: self.degrade_all_employee_tiers()),
            
            ("📱 New mandatory productivity app harvests your biometric data for 'workplace optimization'.",
             lambda: self.affect_all_employees("stress", 25)),
            
            ("🍕 Pizza party subscription launched! $50/month for the privilege of attending pizza parties.",
             lambda: self.affect_all_employees("microtransaction_debt", 600)),
            
            ("⚖️ Class action lawsuit filed. Legal defense funded by employee 'Justice Premium' subscriptions.",
             lambda: self.add_lawsuit_with_fees()),
            
            ("🎭 Team building is now 'gamified' - pay $10 to unlock each trust exercise.",
             lambda: self.gamify_all_departments()),
             
            ("🚗 Parking lot converted to dynamic pricing model - $50/hour during peak times.",
             lambda: self.affect_all_employees("microtransaction_debt", 2000)),
            
            ("❄️ Air conditioning becomes 'climate-as-a-service' - basic tier includes 'rustic warmth' only.",
             lambda: self.affect_all_employees("productivity", -25)),
             
            ("💡 Office lights switched to coin-operated. Quarters not provided (purchase from HR vending machine).",
             lambda: self.charge_all_employees_fees(200)),
             
            ("🚽 Toilet paper is now premium DLC. Basic subscription includes sandpaper alternative.",
             lambda: self.affect_all_employees("stress", 30))
        ]
        
        event_text, event_func = random.choice(enshittified_events)
        print(f"\n📰 PLATFORM UPDATE: {event_text}")
        event_func()
        
        # Enshittification always increases
        self.enshittification_level += random.randint(1, 3)
        self.user_retention_rate -= random.uniform(0.5, 2.0)
        self.platform_fees_collected += random.randint(1000, 10000)

    def affect_all_employees(self, stat, change):
        for emp in self.get_all_employees():
            if stat == "microtransaction_debt":
                emp.microtransaction_debt += change
            else:
                current_val = getattr(emp, stat)
                setattr(emp, stat, max(0, min(100, current_val + change)))

    def charge_all_employees_fees(self, amount):
        for emp in self.get_all_employees():
            emp.microtransaction_debt += random.randint(amount//2, amount)

    def degrade_all_employee_tiers(self):
        for emp in self.get_all_employees():
            emp.enshittify_tier()

    def enshittify_all_departments(self):
        for dept in self.departments.values():
            dept.enshittify_department()

    def add_lawsuit_with_fees(self):
        self.lawsuits += 1
        lawsuit_defense_fee = random.randint(5000, 20000)
        for emp in self.get_all_employees():
            emp.microtransaction_debt += lawsuit_defense_fee
        print(f"All employees auto-enrolled in Legal Defense Premium (${lawsuit_defense_fee:,} each)")

    def gamify_all_departments(self):
        for dept in self.departments.values():
            dept.platform_fees += random.randint(2000, 8000)
        self.affect_all_employees("stress", 20)

    def advance_time(self):
        self.day += 1
        if self.day > 90:  # Quarter ends
            self.day = 1
            self.quarter += 1
            if self.quarter > 4:
                self.quarter = 1
                self.year += 1
                print(f"\n🎊 Welcome to {self.year}! Same enshittification, new calendar!")
                print("This year's theme: 'Monetizing Breathing - Air Premium coming soon!'")
        
        # ENSHITTIFICATION: Daily degradation for all employees
        for emp in self.get_all_employees():
            emp.days_worked += 1
            emp.stress += random.randint(2, 5)  # Increased daily stress
            emp.engagement_score -= random.uniform(0.5, 2.0)  # Gradual engagement loss
            
            # Random microtransaction fees
            if random.random() < 0.3:  # 30% chance daily
                random_fee = random.randint(10, 100)
                emp.microtransaction_debt += random_fee
                fee_reasons = [
                    "Platform maintenance fee",
                    "Algorithm optimization charge",
                    "Data processing surcharge",
                    "Experience enhancement fee",
                    "Productivity monitoring cost",
                    "Engagement tracking charge"
                ]
                print(f"💸 {emp.name} charged ${random_fee} for {random.choice(fee_reasons)}")
            
            # Check for burnout
            if emp.stress >= 100:
                emp.burnout()
        
        # Update department stats
        for dept in self.departments.values():
            dept.update_stats()
        
        # ENSHITTIFICATION: More frequent negative events
        if random.random() < 0.4:  # Increased from 20% to 40%
            self.random_event()
        
        # Quarterly enshittification surge
        if self.day == 1:  # Start of new quarter
            print(f"\n📈 QUARTERLY OPTIMIZATION COMPLETE!")
            print(f"Platform has been enhanced with {random.randint(5, 15)} new monetization features!")
            self.enshittification_level += 5

    def company_status(self):
        total_employees = len(self.get_all_employees())
        avg_stress = sum(emp.stress for emp in self.get_all_employees()) / max(1, total_employees)
        avg_productivity = sum(emp.productivity for emp in self.get_all_employees()) / max(1, total_employees)
        avg_engagement = sum(emp.engagement_score for emp in self.get_all_employees()) / max(1, total_employees)
        total_debt = sum(emp.microtransaction_debt for emp in self.get_all_employees())
        
        # ENSHITTIFICATION: Company value based on extraction, not productivity
        extraction_value = self.platform_fees_collected + total_debt
        
        print(f"\n🏢 {self.name} - Q{self.quarter} {self.year}, Day {self.day}")
        print(f"👥 Total Employees: {total_employees}")
        print(f"😰 Average Stress: {avg_stress:.1f}/100")
        print(f"⚡ Average Productivity: {avg_productivity:.1f}/100")
        print(f"📱 Average Engagement: {avg_engagement:.1f}/100")
        print(f"⚖️ Active Lawsuits: {self.lawsuits}")
        print(f"📈 Enshittification Level: {self.enshittification_level}")
        print(f"💸 Total Debt Extracted: ${total_debt:,}")
        print(f"🎯 User Retention Rate: {self.user_retention_rate:.1f}%")
        print(f"💎 Premium Conversion: {self.premium_conversion_rate:.1f}%")
        print(f"💰 Platform Value: ${extraction_value:,} (based on user exploitation)")
        
        # Enshittification health check
        if self.enshittification_level > 50:
            print("🚨 CRITICAL: Platform approaching peak enshittification!")
            print("   Consider launching 'Classic Experience' premium tier for $99/month")
        elif self.enshittification_level > 30:
            print("⚠️  WARNING: Users starting to notice the enshittification")
            print("   Time to gaslight them about 'enhanced experiences'")

def save_game(company):
    game_data = {
        "company_name": company.name,
        "day": company.day,
        "quarter": company.quarter,
        "year": company.year,
        "lawsuits": company.lawsuits,
        "enshittification_level": company.enshittification_level,
        "platform_fees_collected": company.platform_fees_collected,
        "user_retention_rate": company.user_retention_rate,
        "premium_conversion_rate": company.premium_conversion_rate,
        "departments": {}
    }
    
    for dept_name, dept in company.departments.items():
        game_data["departments"][dept_name] = {
            "morale": dept.morale,
            "efficiency": dept.efficiency,
            "budget": dept.budget,
            "subscription_tier": dept.subscription_tier,
            "platform_fees": dept.platform_fees,
            "feature_degradation_level": dept.feature_degradation_level,
            "employees": [emp.to_dict() for emp in dept.employees]
        }
    
    with open("enshittification_corp_save.json", "w") as f:
        json.dump(game_data, f, indent=2)
    print("💾 Game saved! Your enshittification empire persists...")
    print("(Save file viewing requires Premium Nostalgia Pack - $4.99)")

def load_game():
    try:
        with open("enshittification_corp_save.json", "r") as f:
            data = json.load(f)
        
        company = Company(data["company_name"])
        company.day = data["day"]
        company.quarter = data["quarter"] 
        company.year = data["year"]
        company.lawsuits = data["lawsuits"]
        company.enshittification_level = data.get("enshittification_level", 1)
        company.platform_fees_collected = data.get("platform_fees_collected", 0)
        company.user_retention_rate = data.get("user_retention_rate", 95)
        company.premium_conversion_rate = data.get("premium_conversion_rate", 5)
        
        for dept_name, dept_data in data["departments"].items():
            dept = company.departments[dept_name]
            dept.morale = dept_data["morale"]
            dept.efficiency = dept_data["efficiency"]
            dept.budget = dept_data["budget"]
            dept.subscription_tier = dept_data.get("subscription_tier", "Enterprise Basic")
            dept.platform_fees = dept_data.get("platform_fees", 0)
            dept.feature_degradation_level = dept_data.get("feature_degradation_level", 0)
            
            for emp_data in dept_data["employees"]:
                emp = Employee.from_dict(emp_data)
                dept.add_employee(emp)
        
        print("💾 Game loaded! Welcome back to the enshittification!")
        print("(Loading fee: $2.99 has been auto-charged to your account)")
        return company
    except FileNotFoundError:
        print("💾 No save file found. Initializing fresh enshittification...")
        print("(New game setup fee: $9.99 - because starting should cost money)")
        return Company()

def main():
    print("🏢" + "="*60 + "🏢")
    print("    CORPORATE ENSHITTIFICATION SIMULATOR: MAXIMUM EXTRACTION EDITION")
    print("        'Where User Experience Goes to Die for Shareholder Value'")
    print("                    ✨ Now with 847% more microtransactions! ✨")
    print("🏢" + "="*60 + "🏢")
    
    # ENSHITTIFICATION: Even loading the game has ads
    print("\n📺 [MANDATORY AD] Try Premium Game Loading for ad-free startup! Only $19.99/month!")
    print("⏳ Loading enshittification engine...")
    print("⏳ Optimizing user exploitation algorithms...")
    print("⏳ Preparing monetization opportunities...")
    
    company = load_game()
    
    while True:
        print(f"\n{'='*25} MAIN MENU {'='*25}")
        print("💸 Menu access fee: $0.99 (auto-charged)")
        print("1. 👥 Hire Employee (+ onboarding fees)")
        print("2. 👀 Watch Employees Work (Premium feature)")
        print("3. 📊 View Employee Status (Basic tier)")
        print("4. 🆙 Promote Employee (+ processing fees)")
        print("5. 💰 Give Salary Enhancement Package")
        print("6. 🏆 Recognize Employee (+ engagement fees)")
        print("7. 🏖️ Employee Vacation-as-a-Service")
        print("8. 🔥 Terminate Employee (+ exit fees)")
        print("9. 🏢 Department Overview (Enterprise tier)")
        print("10. 📈 Company Metrics Dashboard")
        print("11. ⏰ Advance Time (+ time processing fee)")
        print("12. 📉 Manually Enshittify (Premium sadism)")
        print("13. 🎯 Launch Marketing Campaign")
        print("14. 💾 Save & Exit (+ cloud storage fee)")
        
        try:
            choice = input("\n🤔 Choose your extraction method: ").strip()
        except (EOFError, KeyboardInterrupt):
            choice = "14"
        
        # ENSHITTIFICATION: Charge fee for menu selection
        menu_fee = random.randint(1, 5)
        print(f"💸 Menu selection fee: ${menu_fee} (convenience charge)")
        
        if choice == "1":
            name = input("👤 Enter employee name: ").strip() or "New Revenue Stream"
            
            print("\n🏢 Available Departments (subscription tiers shown):")
            for i, (dept_name, dept) in enumerate(company.departments.items(), 1):
                tier_indicator = "💎" if "Premium" in dept.subscription_tier else "🥉" if "Basic" in dept.subscription_tier else "🗑️"
                print(f"{i}. {dept_name} ({dept.subscription_tier}) {tier_indicator}")
            
            dept_choice = input("🏢 Choose department (number): ").strip()
            dept_names = list(company.departments.keys())
            
            try:
                dept_name = dept_names[int(dept_choice) - 1]
            except (ValueError, IndexError):
                dept_name = "IT"  # Default
            
            roles = ["Intern", "Junior Associate", "Associate", "Manager", "Engineer", "HR Representative"]
            print(f"\n🎭 Available roles: {', '.join(roles)}")
            print("(Role selection premium: $50 - auto-charged)")
            role = input("🎭 Choose role: ").strip() or "Junior Associate"
            
            emp = Employee(name, role, dept_name)
            company.departments[dept_name].add_employee(emp)
            print(f"\n✅ {name} hired as {role} in {dept_name}!")
            print("Welcome to the extraction machine... 🤖")
            print("(Welcome package fee: $25 - includes mandatory company smile)")

        elif choice == "2":
            employees = company.get_all_employees()
            if not employees:
                print("\n👻 Office is empty. Even the algorithms quit.")
                print("(Empty office viewing fee: $10 - because loneliness costs extra)")
            else:
                print("\n👀 WORK OBSERVATION REPORT (Premium Analytics):")
                print("💸 Surveillance fee: $5 per employee observed")
                print("-" * 50)
                observation_cost = len(employees) * 5
                company.platform_fees_collected += observation_cost
                for emp in employees:
                    print(emp.work())
                print(f"\nTotal observation cost: ${observation_cost}")

        elif choice == "3":
            employees = company.get_all_employees()
            if not employees:
                print("\n👻 No employees to monetize... I mean, monitor.")
            else:
                print(f"\n👤 Select employee (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    debt_indicator = "💸" if emp.microtransaction_debt > 5000 else "💰" if emp.microtransaction_debt > 1000 else "🆓"
                    print(f"{i}. {emp.name} ({emp.role}) {debt_indicator}")
                
                try:
                    emp_idx = int(input("👤 Employee number: ")) - 1
                    status_fee = random.randint(10, 25)
                    employees[emp_idx].microtransaction_debt += status_fee
                    employees[emp_idx].status()
                    print(f"Status report fee: ${status_fee} (charged to employee)")
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Selection error fee: $15")

        elif choice == "4":
            employees = company.get_all_employees()
            if not employees:
                print("\n👻 No one to promote. Auto-promote yourself to 'Chief Enshittification Officer'.")
            else:
                print(f"\n🆙 Select employee to promote (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    promotion_cost = random.randint(1000, 5000)
                    print(f"{i}. {emp.name} ({emp.role}) - Promotion fee: ${promotion_cost}")
                
                try:
                    emp_idx = int(input("🆙 Employee number: ")) - 1
                    employees[emp_idx].promote()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Promotion cancelled.")
                    print("(Cancellation fee: $50 - because we prepared the paperwork)")

        elif choice == "5":
            employees = company.get_all_employees()
            if not employees:
                print("\n💰 Can't enhance salaries of imaginary employees.")
                print("(Imagination consultation fee: $100)")
            else:
                print(f"\n💰 Select employee for salary enhancement (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    enhancement_fee = random.randint(500, 2000)
                    print(f"{i}. {emp.name} (${emp.salary:,}) - Enhancement fee: ${enhancement_fee}")
                
                try:
                    emp_idx = int(input("💰 Employee number: ")) - 1
                    employees[emp_idx].give_raise()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Enhancement revoked.")
                    print("(Revocation processing fee: $75)")

        elif choice == "6":
            employees = company.get_all_employees()
            if not employees:
                print("\n🏆 No one to recognize. Self-recognition fee: $200")
            else:
                print(f"\n🏆 Select employee to recognize (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    recognition_fee = random.randint(100, 500)
                    print(f"{i}. {emp.name} ({emp.role}) - Recognition fee: ${recognition_fee}")
                
                try:
                    emp_idx = int(input("🏆 Employee number: ")) - 1
                    employees[emp_idx].recognize()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Recognition denied.")
                    print("(Denial processing fee: $35)")

        elif choice == "7":
            employees = company.get_all_employees()
            if not employees:
                print("\n🏖️ No one to send on vacation. Lonely vacation fee: $500")
            else:
                print(f"\n🏖️ Select employee for vacation service (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    vacation_cost = random.randint(2000, 6000)
                    stress_indicator = "🔥" if emp.stress > 70 else "😰" if emp.stress > 40 else "😌"
                    print(f"{i}. {emp.name} (Stress: {emp.stress}/100) {stress_indicator} - Vacation cost: ${vacation_cost}")
                
                try:
                    emp_idx = int(input("🏖️ Employee number: ")) - 1
                    employees[emp_idx].take_vacation()
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Vacation cancelled.")
                    print("(Cancellation fee: $200 - dreams don't refund themselves)")

        elif choice == "8":
            employees = company.get_all_employees()
            if not employees:
                print("\n🔥 No one left to terminate. Peak efficiency achieved.")
                print("(Achievement viewing fee: $25)")
            else:
                print(f"\n🔥 Select employee to terminate (1-{len(employees)}):")
                for i, emp in enumerate(employees, 1):
                    termination_cost = random.randint(1000, 4000)
                    print(f"{i}. {emp.name} ({emp.role}) - Termination fee: ${termination_cost}")
                
                try:
                    emp_idx = int(input("🔥 Employee number: ")) - 1
                    emp = employees[emp_idx]
                    company.departments[emp.department].remove_employee(emp)
                    print(f"\n🔥 {emp.name} has been optimized out of existence.")
                    print("Severance package: One (1) NFT of their desk chair.")
                    print("(Severance processing fee: $150)")
                except (ValueError, IndexError):
                    print("❌ Invalid selection. Termination postponed.")
                    print("(Postponement fee: $80)")

        elif choice == "9":
            print("\n🏢 DEPARTMENT OVERVIEW (Enterprise Analytics):")
            print("💸 Department analysis fee: $50 per department")
            print("=" * 60)
            analysis_cost = len(company.departments) * 50
            company.platform_fees_collected += analysis_cost
            for dept in company.departments.values():
                dept.status()
            print(f"Total analysis cost: ${analysis_cost}")

        elif choice == "10":
            print("💸 Company metrics access fee: $100")
            company.platform_fees_collected += 100
            company.company_status()

        elif choice == "11":
            time_fee = random.randint(25, 100)
            print(f"⏰ Time processing fee: ${time_fee}")
            company.platform_fees_collected += time_fee
            company.advance_time()
            print(f"\n📅 Time advanced! Current: Q{company.quarter} {company.year}, Day {company.day}")

        elif choice == "12":
            print("\n📉 MANUAL ENSHITTIFICATION CONTROLS")
            print("(Premium Sadism Package - $199.99)")
            print("1. 🔻 Degrade all employee tiers")
            print("2. 🏢 Enshittify all departments") 
            print("3. 💸 Mass fee collection event")
            print("4. 📱 Deploy new 'engagement' algorithm")
            
            sadism_choice = input("Choose your enshittification: ").strip()
            sadism_fee = random.randint(500, 2000)
            company.platform_fees_collected += sadism_fee
            
            if sadism_choice == "1":
                company.degrade_all_employee_tiers()
                print(f"All employees successfully degraded! Fee: ${sadism_fee}")
            elif sadism_choice == "2":
                company.enshittify_all_departments()
                print(f"All departments optimized for extraction! Fee: ${sadism_fee}")
            elif sadism_choice == "3":
                mass_fee = random.randint(200, 1000)
                company.charge_all_employees_fees(mass_fee)
                print(f"Mass fee collection complete! Base fee: ${mass_fee} per employee")
            elif sadism_choice == "4":
                company.affect_all_employees("engagement_score", -25)
                print("New algorithm deployed! Engagement successfully destroyed!")
            else:
                print("Invalid selection. Consultation fee: $100")

        elif choice == "13":
            print("\n🎯 MARKETING CAMPAIGN LAUNCHER")
            campaigns = [
                ("💎 'Premium Experience' - Gaslight users about degraded service", 2000),
                ("🚀 'Enhanced Efficiency' - Rebrand feature removal as optimization", 1500),
                ("🎉 '2.0 Launch' - Reset everyone to freemium tier", 3000),
                ("💡 'Smart Monetization' - Add fees to previously free features", 2500),
                ("🔄 'User Journey Optimization' - Make everything more annoying", 1000)
            ]
            
            print("Available campaigns:")
            for i, (campaign, cost) in enumerate(campaigns, 1):
                print(f"{i}. {campaign} - Cost: ${cost}")
            
            try:
                campaign_choice = int(input("Select campaign: ")) - 1
                campaign_name, cost = campaigns[campaign_choice]
                company.platform_fees_collected += cost
                company.enshittification_level += random.randint(3, 8)
                company.user_retention_rate -= random.uniform(2, 8)
                company.premium_conversion_rate += random.uniform(0.5, 3)
                
                print(f"\n🎯 Campaign '{campaign_name}' launched!")
                print(f"Cost: ${cost}")
                print(f"Enshittification increased! User retention decreased!")
                print("(Success is measured in extraction, not satisfaction)")
            except (ValueError, IndexError):
                print("Invalid campaign. Marketing confusion fee: $200")

        elif choice == "14":
            save_fee = random.randint(50, 200)
            print(f"💾 Cloud storage fee: ${save_fee}")
            company.platform_fees_collected += save_fee
            save_game(company)
            print("\n👋 Logging off from the enshittification matrix...")
            print("Remember: Every user is just a monetization opportunity waiting to happen!")
            print("Thank you for maximizing shareholder value at Enshittification Industries™")
            print("\n🎊 FINAL ENSHITTIFICATION SCORE:")
            print(f"📈 Enshittification Level: {company.enshittification_level}")
            print(f"💸 Total Fees Extracted: ${company.platform_fees_collected:,}")
            print(f"📉 User Retention Destroyed: {95 - company.user_retention_rate:.1f}%")
            print("(Viewing final score fee: $49.99 - auto-charged)")
            break

        else:
            invalid_fee = random.randint(10, 50)
            company.platform_fees_collected += invalid_fee
            print(f"❌ Invalid choice. User error processing fee: ${invalid_fee}")
            print("The system has noted your incompetence in our engagement algorithm.")

if __name__ == "__main__":
    main()