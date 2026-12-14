#
# Conditional build:
%bcond_with	tests		# test suite

%define		kdeframever	5.105
%define		qt6_ver		6.8.0
%define		kf6_ver		6.14.0
%define		kfname		ktextaddons

Summary:	Various text handling addons for KF6
Summary(pl.UTF-8):	Różne dodatki do obsługi tekstu dla KF6
Name:		kf6-ktextaddons
Version:	2.3.0
Release:	2
License:	BSD
Group:		X11/Libraries
Source0:	https://download.kde.org/stable/ktextaddons/%{kfname}-%{version}.tar.xz
# Source0-md5:	8a25776e2c31b78ebad35d7828a41321
URL:		https://kde.org/
BuildRequires:	Qt6Core-devel >= %{qt6_ver}
BuildRequires:	Qt6Gui-devel >= %{qt6_ver}
BuildRequires:	Qt6Keychain-devel
BuildRequires:	Qt6MultimediaWidgets-devel >= %{qt6_ver}
BuildRequires:	Qt6Network-devel >= %{qt6_ver}
BuildRequires:	Qt6Test-devel >= %{qt6_ver}
BuildRequires:	Qt6TextToSpeech-devel >= %{qt6_ver}
BuildRequires:	Qt6Widgets-devel >= %{qt6_ver}
BuildRequires:	cmake >= 3.20
BuildRequires:	gettext-tools
BuildRequires:	kf6-extra-cmake-modules >= 5.105.0
BuildRequires:	kf6-karchive-devel >= %{kf6_ver}
BuildRequires:	kf6-kconfigwidgets-devel >= %{kf6_ver}
BuildRequires:	kf6-kcoreaddons-devel >= %{kf6_ver}
BuildRequires:	kf6-ki18n-devel >= %{kf6_ver}
BuildRequires:	kf6-kio-devel >= %{kf6_ver}
BuildRequires:	kf6-kwidgetsaddons-devel >= %{kf6_ver}
BuildRequires:	kf6-sonnet-devel >= %{kf6_ver}
BuildRequires:	kf6-syntax-highlighting-devel >= %{kf6_ver}
BuildRequires:	ninja
BuildRequires:	rpmbuild(macros) >= 1.736
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
Requires:	Qt6Core >= %{qt6_ver}
Requires:	Qt6Gui >= %{qt6_ver}
Requires:	Qt6MultimediaWidgets >= %{qt6_ver}
Requires:	Qt6Network >= %{qt6_ver}
Requires:	Qt6TextToSpeech >= %{qt6_ver}
Requires:	Qt6Widgets >= %{qt6_ver}
Requires:	kf6-dirs
Requires:	kf6-karchive >= %{kf6_ver}
Requires:	kf6-kconfigwidgets >= %{kf6_ver}
Requires:	kf6-kcoreaddons >= %{kf6_ver}
Requires:	kf6-ki18n >= %{kf6_ver}
Requires:	kf6-kio >= %{kf6_ver}
Requires:	kf6-kwidgetsaddons >= %{kf6_ver}
Requires:	kf6-sonnet >= %{kf6_ver}
Requires:	kf6-syntax-highlighting >= %{kf6_ver}
Obsoletes:	ktextaddons < 1.5.4-2
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Various text handling addons.

%description -l pl.UTF-8
Różne dodatki do obsługi tekstu.

%package devel
Summary:	Header files for KF6 ktextaddons development
Summary(pl.UTF-8):	Pliki nagłówkowe dla programistów używających KF6 ktextaddons
Group:		X11/Development/Libraries
Requires:	Qt6Core-devel >= %{qt6_ver}
Requires:	Qt6Widgets-devel >= %{qt6_ver}
Requires:	kf6-kconfigwidgets-devel >= %{kf6_ver}
Requires:	kf6-ktextaddons = %{version}-%{release}
Obsoletes:	ktextaddons-devel < 1.5.4-2

%description devel
Header files for KF6 ktextaddons development.

%description devel -l pl.UTF-8
Pliki nagłówkowe dla programistów używających KF6 ktextaddons.

%prep
%setup -q -n %{kfname}-%{version}

%build
%cmake -B build \
	-G Ninja \
	%{!?with_tests:-DBUILD_TESTING=OFF} \
	-DKDE_INSTALL_USE_QT_SYS_PATHS=ON \
	-DQT_MAJOR_VERSION=6

%ninja_build -C build

%if %{with tests}
ctest --test-dir build
%endif

%install
rm -rf $RPM_BUILD_ROOT

%ninja_install -C build

sed -i -e 's|/usr/bin/env python3|/usr/bin/python3|' $RPM_BUILD_ROOT%{_bindir}/*.py

%find_lang %{kfname} --all-name

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files -f %{kfname}.lang
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/kokoro_helper.py
%attr(755,root,root) %{_bindir}/whisper_helper.py
%ghost %{_libdir}/libkokoroinstalltexttospeech.so.1
%{_libdir}/libkokoroinstalltexttospeech.so.*.*.*
%ghost %{_libdir}/libkokorotexttospeech.so.1
%{_libdir}/libkokorotexttospeech.so.*.*.*
%ghost %{_libdir}/libspeechtotextwhisper.so.1
%{_libdir}/libspeechtotextwhisper.so.*.*.*
%ghost %{_libdir}/libspeechtotextwhisperinstall.so.1
%{_libdir}/libspeechtotextwhisperinstall.so.*.*.*
%{_libdir}/libKF6TextAddonsWidgets.so.*.*.*
%ghost %{_libdir}/libKF6TextAddonsWidgets.so.1
%{_libdir}/libKF6TextAutoCorrectionCore.so.*.*.*
%ghost %{_libdir}/libKF6TextAutoCorrectionCore.so.1
%{_libdir}/libKF6TextAutoCorrectionWidgets.so.*.*.*
%ghost %{_libdir}/libKF6TextAutoCorrectionWidgets.so.1
%ghost %{_libdir}/libKF6TextAutoGenerateTextMcpProtocolCore.so.1
%{_libdir}/libKF6TextAutoGenerateTextMcpProtocolCore.so.*.*.*
%ghost %{_libdir}/libKF6TextAutoGenerateTextMcpProtocolWidgets.so.1
%{_libdir}/libKF6TextAutoGenerateTextMcpProtocolWidgets.so.*.*.*
%{_libdir}/libKF6TextCustomEditor.so.*.*.*
%ghost %{_libdir}/libKF6TextCustomEditor.so.1
%{_libdir}/libKF6TextEditTextToSpeech.so.*.*.*
%ghost %{_libdir}/libKF6TextEditTextToSpeech.so.1
%{_libdir}/libKF6TextEmoticonsCore.so.*.*.*
%ghost %{_libdir}/libKF6TextEmoticonsCore.so.1
%{_libdir}/libKF6TextEmoticonsWidgets.so.*.*.*
%ghost %{_libdir}/libKF6TextEmoticonsWidgets.so.1
%{_libdir}/libKF6TextGrammarCheck.so.*.*.*
%ghost %{_libdir}/libKF6TextGrammarCheck.so.1
%{_libdir}/libKF6TextTranslator.so.*.*.*
%ghost %{_libdir}/libKF6TextTranslator.so.1
%{_libdir}/libKF6TextUtils.so.*.*.*
%ghost %{_libdir}/libKF6TextUtils.so.1
%ghost %{_libdir}/libKF6TextAutoGenerateText.so.1
%{_libdir}/libKF6TextAutoGenerateText.so.*.*
%ghost %{_libdir}/libKF6TextSpeechToText.so.1
%{_libdir}/libKF6TextSpeechToText.so.*.*
%{_libdir}/libmcpprotocolclientplugin.so.0
%{_libdir}/libmcpprotocolserverplugin.so.0
%ghost %{_libdir}/libtextautogeneratellamacpp.so.1
%{_libdir}/libtextautogeneratellamacpp.so.*.*.*
%ghost %{_libdir}/libtextautogeneratelmstudio.so.1
%{_libdir}/libtextautogeneratelmstudio.so.*.*.*
%ghost %{_libdir}/libtextautogenerateplugincommon.so.1
%{_libdir}/libtextautogenerateplugincommon.so.*.*.*
%ghost %{_libdir}/libtextautogenerategenericnetwork.so.1
%{_libdir}/libtextautogenerategenericnetwork.so.*.*
%ghost %{_libdir}/libtextautogenerateollama.so.1
%{_libdir}/libtextautogenerateollama.so.*.*
%ghost %{_libdir}/libtextautogenerateollamacloud.so.1
%{_libdir}/libtextautogenerateollamacloud.so.*.*
%ghost %{_libdir}/libtextautogenerateollamacommon.so.1
%{_libdir}/libtextautogenerateollamacommon.so.*.*
%ghost %{_libdir}/libtextautogenerateollamaonline.so.1
%{_libdir}/libtextautogenerateollamaonline.so.*.*
%ghost %{_libdir}/libtextutils-cmark-rc-copy.so.0
%{_libdir}/libtextutils-cmark-rc-copy.so.*.*
%{_libdir}/qt6/plugins/designer/textcustomeditor.so
%{_libdir}/qt6/plugins/designer/texttranslatorwidgets6.so
%dir %{_libdir}/qt6/plugins/kf6/translator
%{_libdir}/qt6/plugins/kf6/translator/translator_bing.so
%{_libdir}/qt6/plugins/kf6/translator/translator_deepl.so
%{_libdir}/qt6/plugins/kf6/translator/translator_google.so
%{_libdir}/qt6/plugins/kf6/translator/translator_libretranslate.so
%{_libdir}/qt6/plugins/kf6/translator/translator_lingva.so
%{_libdir}/qt6/plugins/kf6/translator/translator_yandex.so
%dir %{_libdir}/qt6/plugins/kf6/speechtotext
%{_libdir}/qt6/plugins/kf6/speechtotext/speechtotext_whisper.so
%dir %{_libdir}/qt6/plugins/kf6/textautogeneratetext
%{_libdir}/qt6/plugins/kf6/textautogeneratetext/autogeneratetext_genericnetwork.so
%{_libdir}/qt6/plugins/kf6/textautogeneratetext/autogeneratetext_llamacpp.so
%{_libdir}/qt6/plugins/kf6/textautogeneratetext/autogeneratetext_lmstudio.so
%{_libdir}/qt6/plugins/kf6/textautogeneratetext/autogeneratetext_ollama.so
%{_libdir}/qt6/plugins/kf6/textautogeneratetext/autogeneratetext_ollamacloud.so
%{_libdir}/qt6/plugins/kf6/textautogeneratetext/autogeneratetext_ollamaonline.so
%dir %{_libdir}/qt6/plugins/kf6/textautogeneratetext/mcpprotocol
%{_libdir}/qt6/plugins/kf6/textautogeneratetext/mcpprotocol/autogeneratetext_mcpprotocolclientplugin.so
%{_libdir}/qt6/plugins/kf6/textautogeneratetext/mcpprotocol/autogeneratetext_mcpprotocolserverplugin.so
%dir %{_libdir}/qt6/plugins/texttospeech
%{_libdir}/qt6/plugins/texttospeech/KokoroTextToSpeechPlugin.so
%{_datadir}/config.kcfg/textautogeneratetextglobalconfig.kcfg
%{_datadir}/qlogging-categories6/ktextaddons.categories
%{_datadir}/qlogging-categories6/ktextaddons.renamecategories

%files devel
%defattr(644,root,root,755)
%{_libdir}/libKF6TextAddonsWidgets.so
%{_libdir}/libKF6TextAutoCorrectionCore.so
%{_libdir}/libKF6TextAutoCorrectionWidgets.so
%{_libdir}/libKF6TextAutoGenerateTextMcpProtocolCore.so
%{_libdir}/libKF6TextAutoGenerateTextMcpProtocolWidgets.so
%{_libdir}/libKF6TextCustomEditor.so
%{_libdir}/libKF6TextEditTextToSpeech.so
%{_libdir}/libKF6TextEmoticonsCore.so
%{_libdir}/libKF6TextEmoticonsWidgets.so
%{_libdir}/libKF6TextGrammarCheck.so
%{_libdir}/libKF6TextTranslator.so
%{_libdir}/libKF6TextUtils.so
%{_libdir}/libKF6TextAutoGenerateText.so
%{_libdir}/libKF6TextSpeechToText.so
%{_libdir}/libtextutils-cmark-rc-copy.so
%{_includedir}/KF6/TextAddonsWidgets
%{_includedir}/KF6/TextAutoCorrectionCore
%{_includedir}/KF6/TextAutoCorrectionWidgets
%{_includedir}/KF6/TextAutoGenerateTextMcpProtocolCore
%{_includedir}/KF6/TextAutoGenerateTextMcpProtocolWidgets
%{_includedir}/KF6/TextCustomEditor
%{_includedir}/KF6/TextEditTextToSpeech
%{_includedir}/KF6/TextEmoticonsCore
%{_includedir}/KF6/TextEmoticonsWidgets
%{_includedir}/KF6/TextAutoGenerateText
%{_includedir}/KF6/TextGrammarCheck
%{_includedir}/KF6/TextSpeechToText
%{_includedir}/KF6/TextTranslator
%{_includedir}/KF6/TextUtils
%{_libdir}/cmake/KF6TextAutoGenerateText
%{_libdir}/cmake/KF6TextSpeechToText
%{_libdir}/cmake/KF6TextAddonsWidgets
%{_libdir}/cmake/KF6TextAutoCorrectionCore
%{_libdir}/cmake/KF6TextAutoCorrectionWidgets
%{_libdir}/cmake/KF6TextAutoGenerateTextMcpProtocolCore
%{_libdir}/cmake/KF6TextAutoGenerateTextMcpProtocolWidgets
%{_libdir}/cmake/KF6TextCustomEditor
%{_libdir}/cmake/KF6TextEditTextToSpeech
%{_libdir}/cmake/KF6TextEmoticonsCore
%{_libdir}/cmake/KF6TextEmoticonsWidgets
%{_libdir}/cmake/KF6TextGrammarCheck
%{_libdir}/cmake/KF6TextTranslator
%{_libdir}/cmake/KF6TextUtils
%{_libdir}/cmake/textutils-cmark-rc-copy
