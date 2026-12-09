
import gradio as gr
import os
import urllib.parse
from supabase import create_client

# BuildMate: Osogbo construction marketplace prototype

PRODUCTS = [
    {
        "name": "Concrete Mixer",
        "category": "Equipment Rental",
        "price": "Request rental price",
        "location": "Osogbo",
        "description": "For mixing concrete on building projects.",
        "emoji": "🏗️",
    },
    {
        "name": "Scaffolding",
        "category": "Equipment Rental",
        "price": "Request rental price",
        "location": "Osogbo",
        "description": "For working safely at height on construction sites.",
        "emoji": "🪜",
    },
    {
        "name": "Generator",
        "category": "Equipment Rental",
        "price": "Request rental price",
        "location": "Osogbo",
        "description": "Power support for construction projects.",
        "emoji": "⚡",
    },
    {
        "name": "Cement",
        "category": "Building Materials",
        "price": "Request current price",
        "location": "Osogbo",
        "description": "Contact a supplier for current price and availability.",
        "emoji": "🧱",
    },
    {
        "name": "Building Blocks",
        "category": "Building Materials",
        "price": "Request current price",
        "location": "Osogbo",
        "description": "Ask about block sizes, quantity, and availability.",
        "emoji": "🏠",
    },
    {
        "name": "Sharp Sand",
        "category": "Building Materials",
        "price": "Request current price",
        "location": "Osogbo",
        "description": "Ask suppliers about quantity and delivery options.",
        "emoji": "🚚",
    },
]




def show_products(category, search_text=""):
    results = []
    search_text = (search_text or "").strip().lower()

    for product in PRODUCTS:
        if category != "All" and product["category"] != category:
            continue

        if search_text not in (
            product["name"] + " " +
            product["category"] + " " +
            product["location"] + " " +
            product["description"]
        ).lower():
            continue

        card = f"""
<div style="
    background: white;
    border: 1px solid #C9E5FA;
    border-radius: 14px;
    padding: 20px;
    margin: 12px 0;
    box-shadow: 0 3px 10px rgba(21, 94, 154, 0.08);
">
    <div style="font-size: 32px;">{product['emoji']}</div>
    <h3 style="color: #155E9A; margin: 8px 0;">
        {product['name']}
    </h3>
    <p style="color: #46677F; margin: 6px 0;">
        {product['category']} · {product['location']}
    </p>
    <p style="font-weight: 600; margin: 8px 0;">
        {product['price']}
    </p>
    <p style="color: #46677F; margin-bottom: 0;">
        {product['description']}
    </p>
</div>
"""
        results.append(card)

    return "\n".join(results) or "No listings in this category."




def make_whatsapp_link(product_name):
    message = (
        f"Hello BuildMate! I am interested in {product_name} "
        "in Osogbo. Please share the price and availability."
    )

    # Replace with a real supplier's WhatsApp number later.
    return (
        "https://wa.me/?text="
        + urllib.parse.quote(message)
    )


def enquire(product_name):
    return make_whatsapp_link(product_name)




with gr.Blocks(
    title="BuildMate | Construction Marketplace",
    theme=gr.themes.Soft(
        primary_hue="blue",
        secondary_hue="sky",
        neutral_hue="slate",
    ),
    css="""
    .gradio-container {
    width: 100% !important;
    max-width: 900px !important;
    margin: auto !important;
    padding: 12px !important;
    background: #EAF6FF !important;
    box-sizing: border-box !important;
}

    body, .gradio-container {
        background: #EAF6FF !important;
    }

    .gradio-container .block,
    .gradio-container .form {
        border-color: #C9E5FA !important;
        border-radius: 14px !important;
    }

    .gradio-container button {
        border-radius: 10px !important;
    }

    .gradio-container h1,
    .gradio-container h2,
    .gradio-container h3 {
        color: #155E9A !important;
    }

    .gradio-container .wrap {
        gap: 14px !important;
    }
    /* Mobile-friendly form controls */
.gradio-container input,
.gradio-container textarea,
.gradio-container select {
    font-size: 16px !important;
}

.gradio-container button {
    min-height: 44px !important;
}
    """
) as demo:
    gr.Markdown(
    """
    <div style="
        background: linear-gradient(135deg, #DDF1FF, #F5FAFF);
        padding: 28px;
        border-radius: 18px;
        border: 1px solid #B9DFFF;
        margin-bottom: 20px;
    ">
        <div style="font-size: 14px; color: #2474B8;
                    font-weight: 700; letter-spacing: 2px;">
            YOUR CONSTRUCTION MARKETPLACE
        </div>
        <h1 style="color: #155E9A; margin-bottom: 8px;">
            🏗️ BuildMate
        </h1>
        <p style="color: #46677F; font-size: 17px;">
            Find construction equipment and building materials
            in Osogbo and Ado-Ekiti.
        </p>
        <p style="color: #46677F;">
            Browse listings, compare options, and enquire with suppliers.
        </p>
    </div>
    """
    
    )
    search_box = gr.Textbox(
    label="🔎 Search BuildMate",
    placeholder="Try cement, mixer, generator, or sand...",
    info="Search by product name, category, or location.",
)
    category = gr.Dropdown(
        choices=[
            "All",
            "Equipment Rental",
            "Building Materials",
        ],
        value="All",
        label="Choose a category",
    )

    listings = gr.Markdown()

    category.change(
        show_products,
        inputs=[category, search_box],
        outputs=listings,
    )

    search_box.input(
        show_products,
        inputs=[category, search_box],
        outputs=listings,
    )

    
    gr.Markdown(
        """
        ---
        ## 📍 BuildMate Ekiti — Building Materials

        **Supplier location:** Ado-Ekiti, Ekiti State

        **Price and delivery:** Contact the supplier to confirm current
        prices, availability, and delivery arrangements.

        **Supplier phone:** +234 701 889 8977

        [📞 Call Supplier](tel:+2347018898977)

        [💬 Enquire on WhatsApp](https://wa.me/2347018898977?text=Hello%2C%20I%20am%20interested%20in%20your%20building%20materials%20on%20BuildMate%20Ekiti.)
        """
    )

    gr.HTML(
        """
        <div style="background:white; border:1px solid #C9E5FA;
                    border-radius:14px; padding:20px; margin:12px 0;">
            <div style="font-size:30px;">🚚</div>
            <h3 style="color:#155E9A;">Sharp Sand</h3>
            <p><b>Location:</b> Ado-Ekiti, Ekiti State</p>
            <p>Contact the supplier for current price and delivery.</p>
            <a href="https://wa.me/2347018898977?text=Hello%2C%20I%20am%20interested%20in%20sharp%20sand."
               target="_blank">💬 Enquire about Sharp Sand</a>
        </div>

        <div style="background:white; border:1px solid #C9E5FA;
                    border-radius:14px; padding:20px; margin:12px 0;">
            <div style="font-size:30px;">🪨</div>
            <h3 style="color:#155E9A;">Gravel</h3>
            <p><b>Location:</b> Ado-Ekiti, Ekiti State</p>
            <p>Contact the supplier for current price and delivery.</p>
            <a href="https://wa.me/2347018898977?text=Hello%2C%20I%20am%20interested%20in%20gravel."
               target="_blank">💬 Enquire about Gravel</a>
        </div>

        <div style="background:white; border:1px solid #C9E5FA;
                    border-radius:14px; padding:20px; margin:12px 0;">
            <div style="font-size:30px;">🪨</div>
            <h3 style="color:#155E9A;">Stones</h3>
            <p><b>Location:</b> Ado-Ekiti, Ekiti State</p>
            <p>Contact the supplier for current price and delivery.</p>
            <a href="https://wa.me/2347018898977?text=Hello%2C%20I%20am%20interested%20in%20stones."
               target="_blank">💬 Enquire about Stones</a>
        </div>

        <div style="background:white; border:1px solid #C9E5FA;
                    border-radius:14px; padding:20px; margin:12px 0;">
            <div style="font-size:30px;">🏗️</div>
            <h3 style="color:#155E9A;">Filling Sand</h3>
            <p><b>Location:</b> Ado-Ekiti, Ekiti State</p>
            <p>Contact the supplier for current price and delivery.</p>
            <a href="https://wa.me/2347018898977?text=Hello%2C%20I%20am%20interested%20in%20filling%20sand."
               target="_blank">💬 Enquire about Filling Sand</a>
        </div>
        """
    )



    with gr.Row():
        product = gr.Dropdown(
            choices=[item["name"] for item in PRODUCTS],
            value="Concrete Mixer",
            label="Choose an item to enquire about",
        )

        whatsapp = gr.Button("💬 Prepare WhatsApp Enquiry")

    enquiry_link = gr.Markdown()
    whatsapp.click(
        lambda name: (
            f"[Open WhatsApp enquiry]({enquire(name)})"
        ),
        inputs=product,
        outputs=enquiry_link,
    )

    gr.Markdown(
        """
        ---
        **BuildMate notice:** These are sample listings for demonstration.
        Prices, availability, suppliers, and delivery must be confirmed.
        """
    )
    
    demo.load(
        show_products,
        inputs=[category, search_box],
        outputs=listings,
    )


    

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "10000"))
    )

