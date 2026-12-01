function feat = local_logbandpower_features(X, fs, muBand, betaBand)
    % X: channels x samples
    % FFT periodogram with Hann taper; integrate band power; natural log.

    [nCh, n] = size(X);

    w = 0.5 - 0.5*cos(2*pi*(0:n-1)/(n-1));   % Hann taper
    w = w(:)';
    U = sum(w.^2) / n;                       % window power normalisation

    nfft = n;
    f = (0:floor(nfft/2)) * (fs / nfft);

    muMask   = (f >= muBand(1))   & (f <= muBand(2));
    betaMask = (f >= betaBand(1)) & (f <= betaBand(2));

    feat = zeros(1, 2*nCh);

    for ch = 1:nCh
        x = X(ch, :);
        x = x - mean(x);

        xw = x .* w;
        Y  = fft(xw, nfft);

        P2 = (abs(Y).^2) / (fs * n * U);
        P1 = P2(1:floor(nfft/2)+1);

        if nfft > 1
            P1(2:end-1) = 2 * P1(2:end-1);
        end

        muPow   = trapz(f(muMask),   P1(muMask));
        betaPow = trapz(f(betaMask), P1(betaMask));

        muPow   = max(muPow,   realmin);
        betaPow = max(betaPow, realmin);

        feat(ch)       = log(muPow);
        feat(nCh + ch) = log(betaPow);
    end
end
