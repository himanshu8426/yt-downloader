document.addEventListener('DOMContentLoaded', () => {
    const downloadBtn = document.getElementById('downloadBtn');
    const urlInput = document.getElementById('urlInput');
    const statusMessage = document.getElementById('statusMessage');
    const formatInputs = document.getElementsByName('format');

    downloadBtn.addEventListener('click', async () => {
        const url = urlInput.value.trim();
        
        if (!url) {
            showStatus('Please enter a valid YouTube URL', 'error');
            return;
        }

        let format = 'mp4';
        for (const input of formatInputs) {
            if (input.checked) {
                format = input.value;
                break;
            }
        }

        // Reset UI
        showStatus('', '');
        setLoading(true);

        try {
            const response = await fetch('/api/download', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ url, format }),
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || 'Download failed');
            }

            // Handle file download
            const blob = await response.blob();
            const downloadUrl = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = downloadUrl;
            
            // Try to get filename from headers or default
            const contentDisposition = response.headers.get('Content-Disposition');
            let filename = `download.${format}`;
            if (contentDisposition) {
                const filenameMatch = contentDisposition.match(/filename="?([^"]+)"?/);
                if (filenameMatch && filenameMatch.length === 2)
                    filename = filenameMatch[1];
            }
            
            a.download = filename;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(downloadUrl);
            document.body.removeChild(a);

            showStatus('Download started!', 'success');
            urlInput.value = ''; // Clear input on success

        } catch (error) {
            console.error('Error:', error);
            showStatus(error.message, 'error');
        } finally {
            setLoading(false);
        }
    });

    function setLoading(isLoading) {
        if (isLoading) {
            downloadBtn.classList.add('loading');
            downloadBtn.disabled = true;
        } else {
            downloadBtn.classList.remove('loading');
            downloadBtn.disabled = false;
        }
    }

    function showStatus(message, type) {
        statusMessage.textContent = message;
        statusMessage.className = type;
    }
});
