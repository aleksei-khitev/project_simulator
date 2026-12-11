"""
This file is part of Project Simulator.
Project Simulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.
Project Simulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.
You should have received a copy of the GNU General Public License along with this program. If not, see <https://www.gnu.org/licenses/>.
"""
from team import Team
from project import Project
from report import prepare_report
from config import *

def launch_simulations(simulation_count):
    team = Team()
    accumulated_data = {
        "total time spent on working with feature": [],
        "total time spent on defect fixing": [],
        "total time spent on technical depth fixing": [],
        "total time spent on non profit activities": [],
        "total salary spent on non profit activities": [],
        "total salary spent on profit activities": [],
        "total time spent on meetings": [],
        "total salary spent on meetings": [],
        "total time spent on troubleshooting": [],
        "total salary spent on troubleshooting": [],
        "total time spent on release": [],
        "total salary spent on release": [],
        "total down time due to troubles": [],
        "total down time due to release": [],
        "total down time": [],
        "total down time cost": [],
        "total blocked time": [],
        "total cost": []
    }

    accumulated_troubles = {}
    for trouble in TROUBLES.keys():
        accumulated_troubles[trouble] = []


    for i in range(simulation_count):
        project = Project(team)
        project.play_year()
        accumulated_data["total time spent on working with feature"].append(project.total_time_spent_on_working_with_feature)
        accumulated_data["total time spent on defect fixing"].append(project.total_time_spent_on_defect_fixing)
        accumulated_data["total time spent on technical depth fixing"].append(project.total_time_spent_on_technical_depth_fixing)

        accumulated_data["total time spent on non profit activities"].append(project.total_time_spent_on_non_profit_activities)
        accumulated_data["total salary spent on non profit activities"].append(project.salary_spent_on_non_profit_activities)
        accumulated_data["total salary spent on profit activities"].append(project.salary_spent_on_profit_activities)
        accumulated_data["total time spent on meetings"].append(project.total_time_spent_on_meetings)
        accumulated_data["total salary spent on meetings"].append(project.total_salary_spent_on_meetings)

        accumulated_data["total time spent on troubleshooting"].append(project.total_time_spent_on_troubleshooting)
        accumulated_data["total salary spent on troubleshooting"].append(project.total_salary_spent_on_troubleshooting)

        accumulated_data["total time spent on release"].append(project.total_time_spent_on_release)
        accumulated_data["total salary spent on release"].append(project.total_salary_spent_on_release)

        accumulated_data["total down time due to troubles"].append(project.total_down_time_due_to_troubles)
        accumulated_data["total down time due to release"].append(project.total_down_time_due_to_release)
        accumulated_data["total down time"].append(project.total_downtime)
        accumulated_data["total down time cost"].append(project.total_down_time_cost)
        accumulated_data["total blocked time"].append(project.total_blocked_time)

        accumulated_data["total cost"].append(project.total_cost)

        for trouble, count in project.troubles_count.items():
            accumulated_troubles[trouble].append(count)

    average_data = {}
    for key, value in accumulated_data.items():
        average_data[key] = round(sum(value) / len(value), 2)

    average_troubles = {}
    for key, value in accumulated_troubles.items():
        if (value is not None and len(value) > 0):
            average_troubles[key] = round(sum(value) / len(value), 2)
    return average_data, average_troubles

simulation_count = 100
simulation_results = {}

# Init
average_data, average_troubles = launch_simulations(simulation_count)
simulation_results['Base Example'] = {
    "average data": average_data,
    "average troubles": average_troubles
}

# IT-Org: KPI-1 - Reduced daily meeting time
REGULAR_MEETINGS["daily"]["time"] = 15
average_data, average_troubles = launch_simulations(simulation_count)
simulation_results['IT-Org: KPI-1'] = {
    "average data": average_data,
    "average troubles": average_troubles
}

# Reset to base
REGULAR_MEETINGS["daily"]["time"] = 25

# IT-Org: KPI-2 - Improved estimation accuracy
TASK_ESTIMATION_FAILURE["probability"] = 0.25
average_data, average_troubles = launch_simulations(simulation_count)
simulation_results['IT-Org: KPI-2'] = {
    "average data": average_data,
    "average troubles": average_troubles
}

# Reset to base
TASK_ESTIMATION_FAILURE["probability"] = 0.5

# IT-Org: KPI-3 - Better task details clarification
TASK_DETAILS_CLARIFICATION_FAILURE["probability"] = 0.15
average_data, average_troubles = launch_simulations(simulation_count)
simulation_results['IT-Org: KPI-3'] = {
    "average data": average_data,
    "average troubles": average_troubles
}

# Reset to base
TASK_DETAILS_CLARIFICATION_FAILURE["probability"] = 0.3

# IT-Org: KPI-4 - Less context switching overhead
CONTEXT_SWITCHING["minutes_per_switch"] = 5
average_data, average_troubles = launch_simulations(simulation_count)
simulation_results['IT-Org: KPI-4'] = {
    "average data": average_data,
    "average troubles": average_troubles
}

# Reset to base
CONTEXT_SWITCHING["minutes_per_switch"] = 15

# IT-Org: All Together
REGULAR_MEETINGS["daily"]["time"] = 15
TASK_ESTIMATION_FAILURE["probability"] = 0.25
TASK_DETAILS_CLARIFICATION_FAILURE["probability"] = 0.15
CONTEXT_SWITCHING["minutes_per_switch"] = 5
average_data, average_troubles = launch_simulations(simulation_count)
simulation_results['IT-Org: All Together'] = {
    "average data": average_data,
    "average troubles": average_troubles
}

report = prepare_report(simulation_results, simulation_count)
f = open("generated_reports/report.md", "w", encoding="utf-8")
f.write(report)
f.close()