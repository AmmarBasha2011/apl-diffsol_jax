Last updated: 2026-12-06

# مكتبة diffsol_jax للغة APL

مكتبة diffsol_jax للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `diffsol_jax`.

## التثبيت

```
عمار مكتبة تحميل diffsol_jax
```

أو من داخل مشروعك:

```apl
استورد diffsol_jax
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `diffsol_jax`، فلازم تكون متسطبة:

```
pip install diffsol-jax
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 14، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديفسول_جاكس_بروبليم_ODE_بروبليم` | `diffsol_jax.problem.ODEProblem` | دالة |
| `ديفسول_جاكس_بروبليم_ODE_بروبليم_سولف` | `diffsol_jax.problem.ODEProblem.solve` | دالة |
| `ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع` | `diffsol_jax.solver_type.OdeSolverType` | دالة |
| `ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_كويرك` | `diffsol_jax.solver_type.OdeSolverType.coerce` | دالة |
| `ديفسول_جاكس_لويرينج_قيمة` | `diffsol_jax.lowering.Value` | دالة |
| `ديفسول_جاكس_لويرينج_قيمة_ريف` | `diffsol_jax.lowering.Value.ref` | دالة |
| `ديفسول_جاكس_لويرينج_لويرينج` | `diffsol_jax.lowering.Lowering` | دالة |
| `ديفسول_جاكس_لويرينج_لويرينج_بيند` | `diffsol_jax.lowering.Lowering.bind` | دالة |
| `ديفسول_جاكس_لويرينج_لويرينج_بيند_كونست` | `diffsol_jax.lowering.Lowering.bind_const` | دالة |
| `ديفسول_جاكس_لويرينج_لويرينج_ريسولف` | `diffsol_jax.lowering.Lowering.resolve` | دالة |
| `ديفسول_جاكس_لويرينج_لويرينج_فريش` | `diffsol_jax.lowering.Lowering.fresh` | دالة |
| `ديفسول_جاكس_لويرينج_لويرينج_لوير_يقنس` | `diffsol_jax.lowering.Lowering.lower_eqns` | دالة |
| `ديفسول_جاكس_لويرينج_لويرينج_يميت` | `diffsol_jax.lowering.Lowering.emit` | دالة |
| `ديفسول_جاكس_لويرينج_ماك_ديفسل_صف` | `diffsol_jax.lowering.make_diffsl_tuple` | دالة |
| `ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_BDF` | `diffsol_jax.solver_type.OdeSolverType.BDF` | ثابت |
| `ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_TR_BDF2` | `diffsol_jax.solver_type.OdeSolverType.TR_BDF2` | ثابت |
| `ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_تسيت45` | `diffsol_jax.solver_type.OdeSolverType.TSIT45` | ثابت |
| `ديفسول_جاكس_سولفير_نوع_ود_سولفير_نوع_يسديرك34` | `diffsol_jax.solver_type.OdeSolverType.ESDIRK34` | ثابت |
| `ديفسول_جاكس_سينسيتيفيتي_TYPE_تشيكينج` | `diffsol_jax.sensitivity.TYPE_CHECKING` | ثابت |
