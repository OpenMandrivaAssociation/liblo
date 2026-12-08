%define major 7
%define libname %mklibname lo
%define oldlibname %mklibname lo 7
%define devname %mklibname lo -d

Summary:	Open Sound Control protocol
Name:		liblo
Version:		0.36
Release:		1
License:		LGPL-2.1-or-later
Group:		Sound
Url:		https://liblo.sourceforge.net/
Source0:	https://downloads.sourceforge.net/liblo/%{name}-%{version}.tar.gz
BuildRequires:		autoconf
BuildRequires:		automake
BuildRequires:		doxygen
BuildRequires:		libtool-base
BuildRequires:		make
BuildRequires:		slibtool

%description
LibLO is an implementation of the Open Sound Control protocol for POSIX
systems, started by Steve Harris.

%files
%{_bindir}/osc*

#-----------------------------------------------------------------------------

%package -n %{libname}
Summary:	Dynamic libraries from %{name}
Group:		System/Libraries
%rename %{oldlibname}

%description -n %{libname}
Dynamic libraries from %{name}.

%files -n %{libname}
%{_libdir}/%{name}.so.%{major}*

#-----------------------------------------------------------------------------

%package -n %{devname}
Summary:	Header files and libraries from %{name}
Group:		Development/C
Requires:	%{libname} >= %{version}-%{release}
Provides:	%{name}-devel = %{version}-%{release}

%description -n %{devname}
Libraries and includes files for developing programs based on %{name}.

%files -n %{devname}
%doc AUTHORS NEWS ChangeLog README
%dir %{_includedir}/lo
%{_includedir}/lo/*.h
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

#-----------------------------------------------------------------------------

%prep
%autosetup -p1


%build
#global optflags %%{optflags} -Wno-error -Wno-absolute-value

# do not use ipv6 atm since it causes slowness when calling dssi objects
#	--enable-ipv6
%configure \
	--disable-static 

%make_build


%install
%makeinstall_std
