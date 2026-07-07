# nix/tui.nix — Vera TUI (Ink/React) compiled with tsc and bundled
{ pkgs, veraNpmLib, ... }:
let
  src = ../ui-tui;
  npmDeps = pkgs.fetchNpmDeps {
    inherit src;
    hash = "sha256-RU4qSHgJPMyfRSEJDzkG4+MReDZDc6QbTD2wisa5QE0=";
  };

  npm = veraNpmLib.mkNpmPassthru { folder = "ui-tui"; attr = "tui"; pname = "vera-tui"; };

  packageJson = builtins.fromJSON (builtins.readFile (src + "/package.json"));
  version = packageJson.version;
in
pkgs.buildNpmPackage (npm // {
  pname = "vera-tui";
  inherit src npmDeps version;

  doCheck = false;

  installPhase = ''
    runHook preInstall

    mkdir -p $out/lib/vera-tui

    cp -r dist $out/lib/vera-tui/dist

    # runtime node_modules
    cp -r node_modules $out/lib/vera-tui/node_modules

    # @vera/ink is a file: dependency, we need to copy it in fr
    rm -f $out/lib/vera-tui/node_modules/@vera/ink
    cp -r packages/vera-ink $out/lib/vera-tui/node_modules/@vera/ink

    # package.json needed for "type": "module" resolution
    cp package.json $out/lib/vera-tui/

    runHook postInstall
  '';
})
