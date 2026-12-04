Summary:	Vapoursynth filter to remove (residual) combing
Summary(pl.UTF-8):	Filtr Vapoursynth do usuwania (resztkowego) efektu grzebienia
Name:		vapoursynth-plugin-vinverse
# 44-4 was last version of vapoursynth package containing plugin
Version:	0
%define	snap	20210910
%define	gitref	acdeca22038583d73d420ccf76d0658f06cae3c0
%define	rel	2
Release:	0.%{snap}.%{rel}
License:	GPL v2+
Group:		Libraries
Source0:	https://github.com/vapoursynth/vs-vinverse-obsolete/archive/%{gitref}/vs-vinverse-obsolete-%{gitref}.tar.gz
# Source0-md5:	8cb5fa385e9d8743945bf3be5c413ed8
URL:		https://github.com/vapoursynth/vs-vinverse-obsolete
BuildRequires:	libtool >= 2:1.5
BuildRequires:	vapoursynth-devel >= 80
Requires:	vapoursynth >= 80
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		vs_plugindir	%{py3_sitedir}/vapoursynth/plugins

%description
Vinverse is a simple filter to remove (residual) combing, based on an
AviSynth script by Didee
<http://forum.doom9.org/showthread.php?p=841641#post841641>.

%description -l pl.UTF-8
Vinverse to prosty filtr do usuwania (resztkowego) efektu grzebienia,
oparty na skrypcie AviSynth autorstwa Didée
<http://forum.doom9.org/showthread.php?p=841641#post841641>.

%prep
%setup -q -n vs-vinverse-obsolete-%{gitref}

%build
libtool --tag=CC --mode=compile %{__cc} -c -o src/vinverse.lo %{rpmcflags} %{rpmcppflags} $(pkg-config --cflags vapoursynth) src/vinverse.c
libtool --tag=CC --mode=link %{__cc} -shared -module -avoid-version -o src/vinverse.la %{rpmldflags} %{rpmcflags} src/vinverse.lo -rpath %{vs_plugindir}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{vs_plugindir}

libtool --mode=install install src/vinverse.la $RPM_BUILD_ROOT%{vs_plugindir}

%{__rm} $RPM_BUILD_ROOT%{vs_plugindir}/vinverse.la

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc docs/vinverse.rst
%{vs_plugindir}/vinverse.so
