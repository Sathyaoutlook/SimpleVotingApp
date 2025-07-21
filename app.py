from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_voting_secret_key'

# In-memory storage for voting options and votes
# A more robust app would use a database
voting_options = {
    "option_a": {"name": "Option A", "votes": 0},
    "option_b": {"name": "Option B", "votes": 0},
    "option_c": {"name": "Option C", "votes": 0}
}

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/vote', methods=['GET', 'POST'])
def vote_form():
    if request.method == 'POST':
        selected_option = request.form.get('vote_option')

        if selected_option and selected_option in voting_options:
            voting_options[selected_option]["votes"] += 1
            flash(f"Thank you for voting for {voting_options[selected_option]['name']}!", 'success')
            return redirect(url_for('results'))
        else:
            flash("Please select a valid option to vote.", 'danger')
            return render_template('vote_form.html')
            
    return render_template('vote_form.html', options=voting_options)

@app.route('/results')
def results():
    total_votes = sum(option['votes'] for option in voting_options.values())
    
    # Calculate percentages
    results_with_percentage = []
    for key, data in voting_options.items():
        percentage = (data['votes'] / total_votes * 100) if total_votes > 0 else 0
        results_with_percentage.append({
            "name": data['name'],
            "votes": data['votes'],
            "percentage": round(percentage, 1)
        })
    
    # Sort results by votes in descending order
    sorted_results = sorted(results_with_percentage, key=lambda x: x['votes'], reverse=True)

    return render_template('results.html', results=sorted_results, total_votes=total_votes)

@app.route('/reset_votes')
def reset_votes():
    for key in voting_options:
        voting_options[key]['votes'] = 0
    flash("All votes have been reset!", 'info')
    return redirect(url_for('results'))


if __name__ == '__main__':
    app.run(debug=True, port=5020)