%global tl_name twoxtwogame
%global tl_revision 70423

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.2
Release:	%{tl_revision}.1
Summary:	Visualize 2x2 normal-form games
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/twoxtwogame
License:	apache2 cc-by-4
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/twoxtwogame.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/twoxtwogame.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a package for the visualization of 2x2 normal form games. The
package is based on PGF/TikZ and produces beautiful vector graphics that
are intended for use in scientific publications. The commands include
the creation of graphical representations of 2x2 games, the
visualization of equilibria in 2x2 games and game embeddings for 2x2
games.

