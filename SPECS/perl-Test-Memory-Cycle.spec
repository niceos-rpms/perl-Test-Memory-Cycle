Name:           perl-Test-Memory-Cycle
Version:        1.06
Release:        1%{?dist}
Summary:        Check for memory leaks and circular memory references
Summary(ru):    Проверка утечек памяти и циклических ссылок

License:        Artistic-2.0
URL:            https://metacpan.org/release/Test-Memory-Cycle
Source0:        https://cpan.metacpan.org/modules/by-module/Test/Test-Memory-Cycle-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Devel::Cycle) >= 1.07
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(Getopt::Long)
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(Test::Builder)
BuildRequires:  perl(Test::Builder::Tester)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(Test::Pod) >= 1.14
BuildRequires:  perl(Test::Pod::Coverage) >= 1.04
BuildRequires:  perl(lib)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

Requires:       perl(Devel::Cycle) >= 1.07

# RU: Генераторы могут добавить не-версионированный perl(Devel::Cycle) в Requires;
# RU: исключаем его, оставляя только версионированный Requires выше.
# EN: Auto-generators may add an unversioned perl(Devel::Cycle) to Requires;
# EN: exclude it so only the versioned Requires above remains.
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(Devel::Cycle\\)$

%description
Perl's garbage collection has one big problem: circular references can't get
cleaned up. A circular reference can be as simple as two objects that refer to
each other.

Test::Memory::Cycle is built on top of Devel::Cycle to give you an easy way to
check for these circular references.

%description -l ru
Сборщик мусора Perl имеет одну неприятную особенность: циклические ссылки
(circular references) не очищаются автоматически. Цикл может быть очень простым —
например, два объекта, которые ссылаются друг на друга.

Test::Memory::Cycle построен поверх Devel::Cycle и даёт простой способ проверять
такие циклические ссылки в тестах вашего кода.

%prep
%setup -q -n Test-Memory-Cycle-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%{__rm} -rf %{buildroot}

%{__make} install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc Changes README.md

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.06-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
