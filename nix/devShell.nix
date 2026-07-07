# nix/devShell.nix — Dev shell that delegates setup to each package
#
# Each package in inputsFrom exposes passthru.devShellHook — a bash snippet
# with stamp-checked setup logic. This file collects and runs them all.
{ inputs, ... }: {
  perSystem = { pkgs, system, ... }:
    let
      vera-agent = inputs.self.packages.${system}.default;
      vera-tui = inputs.self.packages.${system}.tui;
      vera-web = inputs.self.packages.${system}.web;
      packages = [ vera-agent vera-tui vera-web ];
    in {
      devShells.default = pkgs.mkShell {
        inputsFrom = packages;
        packages = with pkgs; [
          python312 uv nodejs_22 ripgrep git openssh ffmpeg
        ];

        shellHook = let
          hooks = map (p: p.passthru.devShellHook or "") packages;
          combined = pkgs.lib.concatStringsSep "\n" (builtins.filter (h: h != "") hooks);
        in ''
          echo "Vera Agent dev shell"
          ${combined}
          echo "Ready. Run 'vera' to start."
        '';
      };
    };
}
