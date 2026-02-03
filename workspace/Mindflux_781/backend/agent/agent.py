from google.adk.agents import LlmAgent
from agent.prompt import *
from agent.tools import (
    get_properties,
    list_properties_by_city,
    filter_properties_by_bedrooms,
    check_property_by_zip,
    register_property,
    modifying_property_rent,
    count_total_properties,
    calculate_average_rent,
    count_properties_by_bedroom,
    get_last_updated_property,
    list_unavailable_properties,
    city_with_most_available_properties,
    delete_property_by_address,
    register_landlord,
    get_all_landlords,
    landlord_with_most_available_properties,
    landlord_with_highest_total_rent
)
from constants import AGENT_NAME, AGENT_DESCRIPTION, AGENT_MODEL

root_agent = LlmAgent(
    name=AGENT_NAME,
    model=AGENT_MODEL,
    description=AGENT_DESCRIPTION,
    instruction=ROOT_AGENT_PROMPT,
    tools=[
        get_properties,
        list_properties_by_city,
        filter_properties_by_bedrooms,
        check_property_by_zip,
        modifying_property_rent,
        register_property,
        count_total_properties,
        calculate_average_rent,
        count_properties_by_bedroom,
        get_last_updated_property,
        list_unavailable_properties,
        city_with_most_available_properties,
        delete_property_by_address,
        register_landlord,
        get_all_landlords,
        landlord_with_most_available_properties,
        landlord_with_highest_total_rent
    ]
)