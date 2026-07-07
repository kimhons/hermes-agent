# nix/web.nix — Vera Web Dashboard (Vite/React) frontend build
{ pkgs, veraNpmLib, ... }:
let
  src = ../web;
  npmDeps = pkgs.fetchNpmDeps {
    inherit src;
    hash = "sha256-TS/vrCHbdvXkPcAPxImKzAd2pdDCrKlgYZkXBMQ+TEg=";
  };

  npm = veraNpmLib.mkNpmPassthru { folder = "web"; attr = "web"; pname = "vera-web"; };
in
pkgs.buildNpmPackage (npm // {
  pname = "vera-web";
  version = "0.0.0";
  inherit src npmDeps;

  doCheck = false;

  buildPhase = ''
    npx tsc -b
    npx vite build --outDir dist
  '';

  installPhase = ''
    runHook preInstall
    cp -r dist $out
    runHook postInstall
  '';
})
