from flask import Flask, render_template, send_from_directory, url_for, redirect
from flask_restful import Resource, Api
from flask_uploads import UploadSet, IMAGES, configure_uploads
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileRequired, FileAllowed
from wtforms import SubmitField
import os
from detection import Detect


app = Flask(__name__)
app.config['SECRET_KEY'] = 'aaaasdadassdasdasd'
app.config['UPLOADED_PHOTOS_DEST'] = 'uploads'
photos = UploadSet('photos', IMAGES)
configure_uploads(app, photos)
api = Api(app)
RESULT = ''

class UploadForm(FlaskForm):
    photo = FileField(
        validators=[
            FileAllowed(photos, 'Only images'),
            FileRequired('Field is empty!')
        ]
    )
    submit = SubmitField('Upload')

class DetectAPI(Resource):
    def get(self):
        global RESULT
        return RESULT

api.add_resource(DetectAPI, '/detect')

@app.route('/', methods=['GET', 'POST'])
def upload_image():
    form = UploadForm()
    if form.validate_on_submit():
        filename = photos.save(form.photo.data)
        return redirect(url_for('result_page', filename=filename))
    return render_template('index.html', form=form)

@app.route('/result/<filename>')
def result_page(filename):
    file_path = os.path.join(app.config['UPLOADED_PHOTOS_DEST'], filename)

    image_detection = Detect()
    wynik = image_detection.process(file_path)

    global RESULT
    RESULT = wynik

    return redirect(url_for('detectapi'))

@app.route('/uploads/<filename>')
def get_file(filename):
    return send_from_directory(app.config['UPLOADED_PHOTOS_DEST'], filename)

if __name__ == '__main__':
    app.run(debug=True)
