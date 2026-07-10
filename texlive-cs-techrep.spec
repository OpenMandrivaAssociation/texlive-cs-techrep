%global tl_name cs-techrep
%global tl_revision 78139

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.9.1
Release:	%{tl_revision}.1
Summary:	Technical Reports in Computer Science and Software Engineering
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/cs-techrep
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/cs-techrep.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/cs-techrep.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/cs-techrep.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a class for the creation of technical reports in
computer science and software engineering. The style is a two-column
format similar to IEEE. It is intended for lab reports and provides a
beginner-friendly template example.

