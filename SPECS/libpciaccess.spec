%bcond_with 32bit

Name:           libpciaccess
Version:        0.18.1
Release:        1%{?dist}
Summary:        Library for accessing PCI hardware
Summary(ru):    Библиотека для доступа к аппаратному обеспечению PCI

License:        HPND AND MIT
URL:            https://www.x.org/
Source0:        %{url}/archive/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  xorg-x11-util-macros

Requires:       hwdata

%description
libpciaccess provides a unified API for access to PCI devices. It is used by a
variety of programs and libraries to manage and monitor PCI hardware and
provides safe and efficient access to hardware resources across multiple
operating systems.

%description -l ru
libpciaccess предоставляет унифицированный API для доступа к устройствам PCI.
Библиотека используется различными программами и библиотеками для управления и
мониторинга оборудования PCI и обеспечивает безопасный и эффективный доступ к
аппаратным ресурсам на разных операционных системах.

%package        devel
Summary:        Development files for libpciaccess library
Summary(ru):    Разработка приложений с использованием библиотеки libpciaccess
Requires:       %{name} = %{version}-%{release}
Requires:       pkgconfig

%description -n %{name}-devel
Development files for libpciaccess: headers, unversioned shared library, and a
pkg-config file.

%description -l ru -n %{name}-devel
Файлы для разработки libpciaccess: заголовки, неверсированная .so и pkg-config.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup

%build
%meson
%meson_build

%if %{with 32bit}
%meson32 
%meson32_build
%endif

%install
%meson_install
%if %{with 32bit}
%meson32_install
%endif

rm -f %{buildroot}%{_libdir}/*.la

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc AUTHORS
%{_libdir}/libpciaccess.so.0
%{_libdir}/libpciaccess.so.0.11.*

%files -n %{name}-devel
%{_includedir}/pciaccess.h
%{_libdir}/libpciaccess.so
%{_libdir}/pkgconfig/pciaccess.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 0.18.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
