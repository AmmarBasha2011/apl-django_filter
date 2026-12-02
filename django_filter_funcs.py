"""مولّد تلقائياً — مكتبة django_filter لـ APL.

تصفية جانغو.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_filters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_FILTER_FUNCS = {
    "جانغو_فلتر_بارس_فيرسيون": "django_filters.parse_version",
    "جانغو_فلتر_ريست_فراميورك_باكيندس_دجانجو_صفّي_باكيند": "django_filters.rest_framework.backends.DjangoFilterBackend",
    "جانغو_فلتر_ريست_فراميورك_باكيندس_دجانجو_صفّي_باكيند_إلى_هتمل": "django_filters.rest_framework.backends.DjangoFilterBackend.to_html",
    "جانغو_فلتر_ريست_فراميورك_باكيندس_دجانجو_صفّي_باكيند_جلب_فيلتيرسيت": "django_filters.rest_framework.backends.DjangoFilterBackend.get_filterset",
    "جانغو_فلتر_ريست_فراميورك_باكيندس_دجانجو_صفّي_باكيند_جلب_فيلتيرسيت_كلاس": "django_filters.rest_framework.backends.DjangoFilterBackend.get_filterset_class",
    "جانغو_فلتر_ريست_فراميورك_باكيندس_دجانجو_صفّي_باكيند_جلب_فيلتيرسيت_كوارجس": "django_filters.rest_framework.backends.DjangoFilterBackend.get_filterset_kwargs",
    "جانغو_فلتر_ريست_فراميورك_باكيندس_دجانجو_صفّي_باكيند_صفّي_كويريسيت": "django_filters.rest_framework.backends.DjangoFilterBackend.filter_queryset",
    "جانغو_فلتر_ريست_فراميورك_فيلتيرس_بولين_صفّي": "django_filters.rest_framework.filters.BooleanFilter",
    "جانغو_فلتر_ريست_فراميورك_فيلتيرسيت_صفّي_ضبط": "django_filters.rest_framework.filterset.FilterSet",
    "جانغو_فلتر_عروض_أساس_صفّي_عرض": "django_filters.views.BaseFilterView",
    "جانغو_فلتر_عروض_أساس_صفّي_عرض_جلب": "django_filters.views.BaseFilterView.get",
    "جانغو_فلتر_عروض_صفّي_عرض": "django_filters.views.FilterView",
    "جانغو_فلتر_عروض_صفّي_ميكسين": "django_filters.views.FilterMixin",
    "جانغو_فلتر_عروض_صفّي_ميكسين_جلب_صارم": "django_filters.views.FilterMixin.get_strict",
    "جانغو_فلتر_عروض_صفّي_ميكسين_جلب_فيلتيرسيت": "django_filters.views.FilterMixin.get_filterset",
    "جانغو_فلتر_عروض_صفّي_ميكسين_جلب_فيلتيرسيت_كلاس": "django_filters.views.FilterMixin.get_filterset_class",
    "جانغو_فلتر_عروض_صفّي_ميكسين_جلب_فيلتيرسيت_كوارجس": "django_filters.views.FilterMixin.get_filterset_kwargs",
    "جانغو_فلتر_عروض_وبجيكت_صفّي": "django_filters.views.object_filter",
    "جانغو_فلتر_فيلتيرس_UUID_صفّي": "django_filters.filters.UUIDFilter",
    "جانغو_فلتر_فيلتيرس_أساس_CSV_صفّي": "django_filters.filters.BaseCSVFilter",
    "جانغو_فلتر_فيلتيرس_أساس_مدى_صفّي": "django_filters.filters.BaseRangeFilter",
    "جانغو_فلتر_فيلتيرس_أساس_ين_صفّي": "django_filters.filters.BaseInFilter",
    "جانغو_فلتر_فيلتيرس_بولين_صفّي": "django_filters.filters.BooleanFilter",
    "جانغو_فلتر_فيلتيرس_تاريخ_صفّي": "django_filters.filters.DateFilter",
    "جانغو_فلتر_فيلتيرس_تاريخ_فروم_إلى_مدى_صفّي": "django_filters.filters.DateFromToRangeFilter",
    "جانغو_فلتر_فيلتيرس_تاريخ_مدى_صفّي": "django_filters.filters.DateRangeFilter",
    "جانغو_فلتر_فيلتيرس_تاريخ_مدى_صفّي_صفّي": "django_filters.filters.DateRangeFilter.filter",
    "جانغو_فلتر_فيلتيرس_تاريخ_وقت_صفّي": "django_filters.filters.DateTimeFilter",
    "جانغو_فلتر_فيلتيرس_تاريخ_وقت_فروم_إلى_مدى_صفّي": "django_filters.filters.DateTimeFromToRangeFilter",
    "جانغو_فلتر_فيلتيرس_تشويك_صفّي": "django_filters.filters.ChoiceFilter",
    "جانغو_فلتر_فيلتيرس_تشويك_صفّي_صفّي": "django_filters.filters.ChoiceFilter.filter",
    "جانغو_فلتر_فيلتيرس_تيبيد_تشويك_صفّي": "django_filters.filters.TypedChoiceFilter",
    "جانغو_فلتر_فيلتيرس_تيبيد_مولتيبل_تشويك_صفّي": "django_filters.filters.TypedMultipleChoiceFilter",
    "جانغو_فلتر_فيلتيرس_حرف_صفّي": "django_filters.filters.CharFilter",
    "جانغو_فلتر_فيلتيرس_دوراتيون_صفّي": "django_filters.filters.DurationFilter",
    "جانغو_فلتر_فيلتيرس_رقم_صفّي": "django_filters.filters.NumberFilter",
    "جانغو_فلتر_فيلتيرس_رقم_صفّي_جلب_أقصى_فاليداتور": "django_filters.filters.NumberFilter.get_max_validator",
    "جانغو_فلتر_فيلتيرس_صفّي": "django_filters.filters.Filter",
    "جانغو_فلتر_فيلتيرس_صفّي_جلب_ميثود": "django_filters.filters.Filter.get_method",
    "جانغو_فلتر_فيلتيرس_صفّي_صفّي": "django_filters.filters.Filter.filter",
    "جانغو_فلتر_فيلتيرس_صفّي_ميثود": "django_filters.filters.FilterMethod",
    "جانغو_فلتر_فيلتيرس_كل_قيم_صفّي": "django_filters.filters.AllValuesFilter",
    "جانغو_فلتر_فيلتيرس_كل_قيم_مولتيبل_صفّي": "django_filters.filters.AllValuesMultipleFilter",
    "جانغو_فلتر_فيلتيرس_كويري_ضبط_ريكويست_ميكسين": "django_filters.filters.QuerySetRequestMixin",
    "جانغو_فلتر_فيلتيرس_كويري_ضبط_ريكويست_ميكسين_جلب_ريكويست": "django_filters.filters.QuerySetRequestMixin.get_request",
    "جانغو_فلتر_فيلتيرس_كويري_ضبط_ريكويست_ميكسين_جلب_كويريسيت": "django_filters.filters.QuerySetRequestMixin.get_queryset",
    "جانغو_فلتر_فيلتيرس_لوكوب_تشويك_صفّي": "django_filters.filters.LookupChoiceFilter",
    "جانغو_فلتر_فيلتيرس_لوكوب_تشويك_صفّي_جلب_لوكوب_تشويسيس": "django_filters.filters.LookupChoiceFilter.get_lookup_choices",
    "جانغو_فلتر_فيلتيرس_لوكوب_تشويك_صفّي_صفّي": "django_filters.filters.LookupChoiceFilter.filter",
    "جانغو_فلتر_فيلتيرس_لوكوب_تشويك_صفّي_نورماليز_لوكوب": "django_filters.filters.LookupChoiceFilter.normalize_lookup",
    "جانغو_فلتر_فيلتيرس_مدى_صفّي": "django_filters.filters.RangeFilter",
    "جانغو_فلتر_فيلتيرس_مدى_صفّي_صفّي": "django_filters.filters.RangeFilter.filter",
    "جانغو_فلتر_فيلتيرس_موديل_تشويك_صفّي": "django_filters.filters.ModelChoiceFilter",
    "جانغو_فلتر_فيلتيرس_موديل_مولتيبل_تشويك_صفّي": "django_filters.filters.ModelMultipleChoiceFilter",
    "جانغو_فلتر_فيلتيرس_مولتيبل_تشويك_صفّي": "django_filters.filters.MultipleChoiceFilter",
    "جانغو_فلتر_فيلتيرس_مولتيبل_تشويك_صفّي_جلب_صفّي_محمول": "django_filters.filters.MultipleChoiceFilter.get_filter_predicate",
    "جانغو_فلتر_فيلتيرس_مولتيبل_تشويك_صفّي_صفّي": "django_filters.filters.MultipleChoiceFilter.filter",
    "جانغو_فلتر_فيلتيرس_مولتيبل_تشويك_صفّي_يس_نوب": "django_filters.filters.MultipleChoiceFilter.is_noop",
    "جانغو_فلتر_فيلتيرس_نوميريك_مدى_صفّي": "django_filters.filters.NumericRangeFilter",
    "جانغو_فلتر_فيلتيرس_نوميريك_مدى_صفّي_صفّي": "django_filters.filters.NumericRangeFilter.filter",
    "جانغو_فلتر_فيلتيرس_ورديرينج_صفّي": "django_filters.filters.OrderingFilter",
    "جانغو_فلتر_فيلتيرس_ورديرينج_صفّي_بويلد_تشويسيس": "django_filters.filters.OrderingFilter.build_choices",
    "جانغو_فلتر_فيلتيرس_ورديرينج_صفّي_جلب_ورديرينج_قيمة": "django_filters.filters.OrderingFilter.get_ordering_value",
    "جانغو_فلتر_فيلتيرس_ورديرينج_صفّي_صفّي": "django_filters.filters.OrderingFilter.filter",
    "جانغو_فلتر_فيلتيرس_ورديرينج_صفّي_نورماليز_فيلدس": "django_filters.filters.OrderingFilter.normalize_fields",
    "جانغو_فلتر_فيلتيرس_وقت_صفّي": "django_filters.filters.TimeFilter",
    "جانغو_فلتر_فيلتيرس_وقت_مدى_صفّي": "django_filters.filters.TimeRangeFilter",
    "جانغو_فلتر_فيلتيرس_يسو_تاريخ_وقت_صفّي": "django_filters.filters.IsoDateTimeFilter",
    "جانغو_فلتر_فيلتيرس_يسو_تاريخ_وقت_فروم_إلى_مدى_صفّي": "django_filters.filters.IsoDateTimeFromToRangeFilter",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط": "django_filters.filterset.BaseFilterSet",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_جلب_صفّي_اسم": "django_filters.filterset.BaseFilterSet.get_filter_name",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_جلب_فورم_كلاس": "django_filters.filterset.BaseFilterSet.get_form_class",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_جلب_فيلتيرس": "django_filters.filterset.BaseFilterSet.get_filters",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_جلب_فيلدس": "django_filters.filterset.BaseFilterSet.get_fields",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_صفّي_فور_فيلد": "django_filters.filterset.BaseFilterSet.filter_for_field",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_صفّي_فور_لوكوب": "django_filters.filterset.BaseFilterSet.filter_for_lookup",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_صفّي_كويريسيت": "django_filters.filterset.BaseFilterSet.filter_queryset",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_هاندل_ونريكوجنيزيد_فيلد": "django_filters.filterset.BaseFilterSet.handle_unrecognized_field",
    "جانغو_فلتر_فيلتيرسيت_أساس_صفّي_ضبط_يس_فاليد": "django_filters.filterset.BaseFilterSet.is_valid",
    "جانغو_فلتر_فيلتيرسيت_ريموت_كويريسيت": "django_filters.filterset.remote_queryset",
    "جانغو_فلتر_فيلتيرسيت_صفّي_ضبط": "django_filters.filterset.FilterSet",
    "جانغو_فلتر_فيلتيرسيت_صفّي_ضبط_خيارات": "django_filters.filterset.FilterSetOptions",
    "جانغو_فلتر_فيلتيرسيت_صفّي_ضبط_ميتاكلاس": "django_filters.filterset.FilterSetMetaclass",
    "جانغو_فلتر_فيلتيرسيت_صفّي_ضبط_ميتاكلاس_جلب_ديكلاريد_فيلتيرس": "django_filters.filterset.FilterSetMetaclass.get_declared_filters",
    "جانغو_فلتر_فيلتيرسيت_فيلتيرسيت_فاكتوري": "django_filters.filterset.filterset_factory",
    "جانغو_فلتر_فيلتيرسيت_ونكنون_فيلد_بيهافيور": "django_filters.filterset.UnknownFieldBehavior",
    "جانغو_فلتر_فيلدس_أساس_CSV_فيلد": "django_filters.fields.BaseCSVField",
    "جانغو_فلتر_فيلدس_أساس_CSV_فيلد_كلين": "django_filters.fields.BaseCSVField.clean",
    "جانغو_فلتر_فيلدس_أساس_مدى_فيلد": "django_filters.fields.BaseRangeField",
    "جانغو_فلتر_فيلدس_أساس_مدى_فيلد_كلين": "django_filters.fields.BaseRangeField.clean",
    "جانغو_فلتر_فيلدس_تاريخ_مدى_فيلد": "django_filters.fields.DateRangeField",
    "جانغو_فلتر_فيلدس_تاريخ_مدى_فيلد_كومبريس": "django_filters.fields.DateRangeField.compress",
    "جانغو_فلتر_فيلدس_تاريخ_وقت_مدى_فيلد": "django_filters.fields.DateTimeRangeField",
    "جانغو_فلتر_فيلدس_تشويك_فيلد": "django_filters.fields.ChoiceField",
    "جانغو_فلتر_فيلدس_تشويك_مكرر": "django_filters.fields.ChoiceIterator",
    "جانغو_فلتر_فيلدس_تشويك_مكرر_ميكسين": "django_filters.fields.ChoiceIteratorMixin",
    "جانغو_فلتر_فيلدس_لوكوب": "django_filters.fields.Lookup",
    "جانغو_فلتر_فيلدس_لوكوب_تشويك_فيلد": "django_filters.fields.LookupChoiceField",
    "جانغو_فلتر_فيلدس_لوكوب_تشويك_فيلد_كومبريس": "django_filters.fields.LookupChoiceField.compress",
    "جانغو_فلتر_فيلدس_مدى_فيلد": "django_filters.fields.RangeField",
    "جانغو_فلتر_فيلدس_مدى_فيلد_كومبريس": "django_filters.fields.RangeField.compress",
    "جانغو_فلتر_فيلدس_موديل_تشويك_فيلد": "django_filters.fields.ModelChoiceField",
    "جانغو_فلتر_فيلدس_موديل_تشويك_فيلد_إلى_بيثون": "django_filters.fields.ModelChoiceField.to_python",
    "جانغو_فلتر_فيلدس_موديل_تشويك_مكرر": "django_filters.fields.ModelChoiceIterator",
    "جانغو_فلتر_فيلدس_موديل_مولتيبل_تشويك_فيلد": "django_filters.fields.ModelMultipleChoiceField",
    "جانغو_فلتر_فيلدس_مولتيبل_تشويك_فيلد": "django_filters.fields.MultipleChoiceField",
    "جانغو_فلتر_فيلدس_وقت_مدى_فيلد": "django_filters.fields.TimeRangeField",
    "جانغو_فلتر_فيلدس_يسو_تاريخ_وقت_فيلد": "django_filters.fields.IsoDateTimeField",
    "جانغو_فلتر_فيلدس_يسو_تاريخ_وقت_فيلد_ستربتيم": "django_filters.fields.IsoDateTimeField.strptime",
    "جانغو_فلتر_فيلدس_يسو_تاريخ_وقت_مدى_فيلد": "django_filters.fields.IsoDateTimeRangeField",
    "جانغو_فلتر_كومبات_يس_كريسبي": "django_filters.compat.is_crispy",
    "جانغو_فلتر_كونف_سيتينجس": "django_filters.conf.Settings",
    "جانغو_فلتر_كونف_سيتينجس_تشانج_سيتينج": "django_filters.conf.Settings.change_setting",
    "جانغو_فلتر_كونف_سيتينجس_جلب_سيتينج": "django_filters.conf.Settings.get_setting",
    "جانغو_فلتر_كونف_يس_كالابل": "django_filters.conf.is_callable",
    "جانغو_فلتر_وتيلس_ترانسلات_فاليداتيون": "django_filters.utils.translate_validation",
    "جانغو_فلتر_وتيلس_تري_دبفيلد": "django_filters.utils.try_dbfield",
    "جانغو_فلتر_وتيلس_جلب_فيلد_أجزاء": "django_filters.utils.get_field_parts",
    "جانغو_فلتر_وتيلس_جلب_كل_موديل_فيلدس": "django_filters.utils.get_all_model_fields",
    "جانغو_فلتر_وتيلس_جلب_موديل_فيلد": "django_filters.utils.get_model_field",
    "جانغو_فلتر_وتيلس_ديبريكات": "django_filters.utils.deprecate",
    "جانغو_فلتر_وتيلس_ريسولف_فيلد": "django_filters.utils.resolve_field",
    "جانغو_فلتر_وتيلس_رينام_اتريبوتيس_أساس": "django_filters.utils.RenameAttributesBase",
    "جانغو_فلتر_وتيلس_رينام_اتريبوتيس_أساس_جلب_اسم": "django_filters.utils.RenameAttributesBase.get_name",
    "جانغو_فلتر_وتيلس_فيربوس_فيلد_اسم": "django_filters.utils.verbose_field_name",
    "جانغو_فلتر_وتيلس_فيربوس_لوكوب_يكسبر": "django_filters.utils.verbose_lookup_expr",
    "جانغو_فلتر_وتيلس_لابيل_فور_صفّي": "django_filters.utils.label_for_filter",
    "جانغو_فلتر_وتيلس_ميجراتيون_نوتيك": "django_filters.utils.MigrationNotice",
    "جانغو_فلتر_وتيلس_هاندل_تيميزون": "django_filters.utils.handle_timezone",
    "جانغو_فلتر_ويدجيتس_CSV_ويدجيت": "django_filters.widgets.CSVWidget",
    "جانغو_فلتر_ويدجيتس_أساس_CSV_ويدجيت": "django_filters.widgets.BaseCSVWidget",
    "جانغو_فلتر_ويدجيتس_أساس_CSV_ويدجيت_ريندير": "django_filters.widgets.BaseCSVWidget.render",
    "جانغو_فلتر_ويدجيتس_أساس_CSV_ويدجيت_قيمة_فروم_داتاديكت": "django_filters.widgets.BaseCSVWidget.value_from_datadict",
    "جانغو_فلتر_ويدجيتس_بولين_ويدجيت": "django_filters.widgets.BooleanWidget",
    "جانغو_فلتر_ويدجيتس_بولين_ويدجيت_ريندير": "django_filters.widgets.BooleanWidget.render",
    "جانغو_فلتر_ويدجيتس_بولين_ويدجيت_قيمة_فروم_داتاديكت": "django_filters.widgets.BooleanWidget.value_from_datadict",
    "جانغو_فلتر_ويدجيتس_تاريخ_مدى_ويدجيت": "django_filters.widgets.DateRangeWidget",
    "جانغو_فلتر_ويدجيتس_سوفيكسيد_مولتي_ويدجيت": "django_filters.widgets.SuffixedMultiWidget",
    "جانغو_فلتر_ويدجيتس_سوفيكسيد_مولتي_ويدجيت_جلب_كونتيكست": "django_filters.widgets.SuffixedMultiWidget.get_context",
    "جانغو_فلتر_ويدجيتس_سوفيكسيد_مولتي_ويدجيت_ديكومبريس": "django_filters.widgets.SuffixedMultiWidget.decompress",
    "جانغو_فلتر_ويدجيتس_سوفيكسيد_مولتي_ويدجيت_ريبلاك_اسم": "django_filters.widgets.SuffixedMultiWidget.replace_name",
    "جانغو_فلتر_ويدجيتس_سوفيكسيد_مولتي_ويدجيت_سوفيكسيد": "django_filters.widgets.SuffixedMultiWidget.suffixed",
    "جانغو_فلتر_ويدجيتس_سوفيكسيد_مولتي_ويدجيت_قيمة_فروم_داتاديكت": "django_filters.widgets.SuffixedMultiWidget.value_from_datadict",
    "جانغو_فلتر_ويدجيتس_سوفيكسيد_مولتي_ويدجيت_قيمة_وميتيد_فروم_بيانات": "django_filters.widgets.SuffixedMultiWidget.value_omitted_from_data",
    "جانغو_فلتر_ويدجيتس_كويري_اري_ويدجيت": "django_filters.widgets.QueryArrayWidget",
    "جانغو_فلتر_ويدجيتس_كويري_اري_ويدجيت_قيمة_فروم_داتاديكت": "django_filters.widgets.QueryArrayWidget.value_from_datadict",
    "جانغو_فلتر_ويدجيتس_لوكوب_تشويك_ويدجيت": "django_filters.widgets.LookupChoiceWidget",
    "جانغو_فلتر_ويدجيتس_لوكوب_تشويك_ويدجيت_ديكومبريس": "django_filters.widgets.LookupChoiceWidget.decompress",
    "جانغو_فلتر_ويدجيتس_لينك_ويدجيت": "django_filters.widgets.LinkWidget",
    "جانغو_فلتر_ويدجيتس_لينك_ويدجيت_خيار_نص": "django_filters.widgets.LinkWidget.option_string",
    "جانغو_فلتر_ويدجيتس_لينك_ويدجيت_ريندير": "django_filters.widgets.LinkWidget.render",
    "جانغو_فلتر_ويدجيتس_لينك_ويدجيت_ريندير_خيار": "django_filters.widgets.LinkWidget.render_option",
    "جانغو_فلتر_ويدجيتس_لينك_ويدجيت_ريندير_خيارات": "django_filters.widgets.LinkWidget.render_options",
    "جانغو_فلتر_ويدجيتس_لينك_ويدجيت_قيمة_فروم_داتاديكت": "django_filters.widgets.LinkWidget.value_from_datadict",
    "جانغو_فلتر_ويدجيتس_مدى_ويدجيت": "django_filters.widgets.RangeWidget",
    "جانغو_فلتر_ويدجيتس_مدى_ويدجيت_ديكومبريس": "django_filters.widgets.RangeWidget.decompress",
    "جانغو_فلتر_يكسيبتيونس_فيلد_لوكوب_خطأ": "django_filters.exceptions.FieldLookupError",
}

DJANGO_FILTER_CONSTS = {
    "جانغو_فلتر_عروض_ALL_فيلدس": "django_filters.views.ALL_FIELDS",
    "جانغو_فلتر_فيلتيرس_دجانجو_50": "django_filters.filters.DJANGO_50",
    "جانغو_فلتر_فيلتيرس_لوكوب_SEP": "django_filters.filters.LOOKUP_SEP",
    "جانغو_فلتر_فيلتيرسيت_ALL_فيلدس": "django_filters.filterset.ALL_FIELDS",
    "جانغو_فلتر_فيلتيرسيت_لوكوب_SEP": "django_filters.filterset.LOOKUP_SEP",
    "جانغو_فلتر_فيلدس_دجانجو_50": "django_filters.fields.DJANGO_50",
    "جانغو_فلتر_فيلدس_يسو_تاريخ_وقت_فيلد_ISO_8601": "django_filters.fields.IsoDateTimeField.ISO_8601",
    "جانغو_فلتر_كونستانتس_ALL_فيلدس": "django_filters.constants.ALL_FIELDS",
    "جانغو_فلتر_وتيلس_لوكوب_SEP": "django_filters.utils.LOOKUP_SEP",
}

IMPORT_MODULES = ['django_filters', 'django_filters.compat', 'django_filters.conf', 'django_filters.constants', 'django_filters.exceptions', 'django_filters.fields', 'django_filters.filters', 'django_filters.filterset', 'django_filters.rest_framework.backends', 'django_filters.rest_framework.filters', 'django_filters.rest_framework.filterset', 'django_filters.utils', 'django_filters.views', 'django_filters.widgets']
IMPORT_CHECK = r"(?<![\w.])(?:django_filters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_FILTER_HELP = [
    "# django_filter - تصفية جانغو",
]

_DJANGO_FILTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_filter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_FILTER_CONSTS:
        return DJANGO_FILTER_CONSTS[word]
    if word in DJANGO_FILTER_FUNCS:
        return DJANGO_FILTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_FILTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_FILTER_TOKEN.sub(_django_filter_replace, text)
