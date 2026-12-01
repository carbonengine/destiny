"""Regression contracts for omissions that a documentation parser can hide."""
import unittest


class SourceTests(unittest.TestCase):
    def extract(self, text):
        from destiny_docs.extract import extract_source
        return extract_source("src/example.h", text.encode())

    def test_individual_declarators_and_using(self):
        result = self.extract("class V { public: double x,y,z; using Base::unlock; };\n")
        self.assertEqual(result["diagnostics"], [])
        names = {r["name"] for r in result["records"]}
        self.assertTrue({"V", "x", "y", "z", "Base::unlock"} <= names)
        fields = [r for r in result["records"] if r["name"] in {"x", "y", "z"}]
        self.assertEqual(len({r["id"] for r in fields}), 3)
        self.assertEqual({r["access"] for r in fields}, {"public"})

    def test_all_conditional_variants_and_macros(self):
        result = self.extract('#define TASK(A) AutoTasklet _at(TheTimer, A)\n#if 0\nint hidden;\n#elif X\nint visible;\n#else\nint fallback;\n#endif\n#undef TASK\n')
        self.assertEqual(result["diagnostics"], [])
        records = result["records"]
        self.assertTrue({"hidden", "visible", "fallback", "TASK"} <= {r["name"] for r in records})
        self.assertTrue(all(r["conditions"] for r in records if r["name"] in {"hidden", "visible", "fallback"}))
        macro = next(r for r in records if r["kind"] == "macro_definition")
        self.assertIn("AutoTasklet _at", macro["replacement"])
        self.assertNotIn("_at", {r["name"] for r in records})

    def test_macro_types_and_tests_preserve_source(self):
        source = 'BLUE_INTERFACE(IShip) : IRoot { virtual int Get() = 0; };\nBLUE_CLASS(Ship) { public: EXPOSE_TO_BLUE(); int x; };\nTEST(Ship, Default) { int local = 1; }\n'
        result = self.extract(source)
        self.assertEqual(result["diagnostics"], [])
        self.assertTrue({"IShip", "Get", "Ship", "Ship.Default", "local"} <= {r["name"] for r in result["records"]})
        for r in result["records"]:
            span = r["source"]
            self.assertEqual(r["spelling"], source.encode()[span["start_byte"]:span["end_byte"]].decode())

    def test_templates_overloads_locals_and_comments(self):
        result = self.extract('namespace N {\n// template<class Fake> struct Fiction {};\ntemplate<class T> struct Box { T value; void f(int x); void f(double x) const; };\nint f() { auto lambda = [](int p) { return p; }; return lambda(1); }\n}\n')
        self.assertEqual(result["diagnostics"], [])
        self.assertNotIn("Fiction", {r["name"] for r in result["records"]})
        self.assertEqual(len([r for r in result["records"] if r["name"] == "f"]), 3)
        self.assertTrue(any(r["kind"] == "lambda" for r in result["records"]))
        self.assertTrue(any(r["kind"] == "template_parameter" for r in result["records"]))

    def test_unhandled_syntax_reported(self):
        result = self.extract("struct Broken { int value @@@; };\n")
        self.assertTrue(result["diagnostics"])

    def test_missing_anonymous_token_is_reported(self):
        self.assertTrue(self.extract("int x")["diagnostics"])

    def test_initializers_do_not_invent_callables_or_parameters(self):
        result = self.extract('void f(int x, int y) { auto lambda = [](int p) { return p; }; V value(x,y); V unknown(A,B); int prototype(int); }\n')
        records = {r["name"]: r for r in result["records"]}
        self.assertEqual(records["lambda"]["kind"], "local")
        self.assertEqual(records["value"]["kind"], "local")
        self.assertEqual(records["value"]["initializer"], "(x,y)")
        self.assertEqual(records["unknown"]["kind"], "ambiguous_declaration")
        self.assertEqual(records["prototype"]["kind"], "function")
        self.assertEqual(len([r for r in result["records"] if r["kind"] == "parameter"]), 4)
        from destiny_docs.validation import validate_extraction
        validate_extraction(result)

    def test_function_pointer_parameter_is_not_an_initializer(self):
        result = self.extract('void f() { int (*callback)(int); }\n')
        callback = next(r for r in result["records"] if r["name"] == "callback")
        self.assertEqual(callback["kind"], "local")
        self.assertEqual(len([r for r in result["records"] if r["kind"] == "parameter"]), 1)
        from destiny_docs.validation import validate_extraction
        validate_extraction(result)
        # This grammar instead parses an unknown-type variant as two nested
        # calls. Until disambiguated it must fail, never silently omit callback.
        self.assertTrue(self.extract('void f() { int (*callback)(Value); }\n')["diagnostics"])

    def test_inline_comments_do_not_attach_to_next_declaration(self):
        result = self.extract('int a; // only a\nint b;\n// only c\nint c;\n')
        records = {r["name"]: r for r in result["records"]}
        self.assertEqual([c["text"] for c in records["a"]["comments"]], ["// only a"])
        self.assertEqual(records["b"]["comments"], [])
        self.assertEqual([c["text"] for c in records["c"]["comments"]], ["// only c"])

    def test_macro_test_metadata_is_original_spelling(self):
        source = 'TEST_F(Suite, Constructor) { int x; }\n'
        r = next(r for r in self.extract(source)["records"] if r["kind"] == "test")
        self.assertNotIn("type", r)
        self.assertNotIn("parameters", r)
        span = r["declarator_source"]
        self.assertEqual(source[span["start_byte"]:span["end_byte"]], 'TEST_F(Suite, Constructor)')

    def test_conditional_else_fragment_is_not_a_declaration(self):
        result = self.extract('void f() { if (ok) act();\n#if 0\nelse\nCCP_LOGWARN_CH(ch, "message");\n#endif\n}\n')
        self.assertEqual(result["diagnostics"], [])
        self.assertFalse(any(r["kind"] == "local" for r in result["records"]))
        macro = next(r for r in result["records"] if r["kind"] == "macro_use")
        self.assertEqual(macro["conditions"][0]["directive"], "#if 0")

    def test_mixed_case_external_macro_candidates(self):
        result = self.extract('void f() { Py_INCREF(obj); PyTuple_SET_ITEM(t,0,obj); Py_RETURN_NONE; PyObject_Call(obj); }\n')
        uses = {r["name"]: r for r in result["records"] if r["kind"] == "macro_use"}
        self.assertTrue({"Py_INCREF", "PyTuple_SET_ITEM", "Py_RETURN_NONE"} <= uses.keys())
        self.assertTrue(all(r["resolution"] == "external_candidate" for r in uses.values()))
        self.assertNotIn("PyObject_Call", uses)

    def test_legacy_modifiers_and_operator_calls(self):
        source = '_CRTIMP2 _Prhand _Raise_handler;\nvoid __cdecl raise();\nBOOL APIENTRY DllMain(int arg) { return 1; }\nvoid f() { int value = this->operator[](1); operator delete(ptr.back()); log("id " CCP_INT64_FORMAT, id); }\n'
        result = self.extract(source)
        self.assertEqual(result["diagnostics"], [])
        self.assertTrue({"_Raise_handler", "raise", "DllMain", "value"} <= {r["name"] for r in result["records"]})

    def test_callable_metadata_and_function_pointer_distinction(self):
        result = self.extract('struct V { virtual int f(const V& v, int n=3) const = 0; int (*callback)(int); int a=1,b=2; };\n')
        f = next(r for r in result["records"] if r["name"] == "f")
        self.assertEqual([p["type"] for p in f.get("parameters", [])], ["const V&", "int"])
        self.assertEqual(f["parameters"][1]["default"], "3")
        self.assertIn("const", f["qualifiers"])
        self.assertIn("virtual", f["qualifiers"])
        callback = next(r for r in result["records"] if r["name"] == "callback")
        self.assertEqual(callback["kind"], "field")
        self.assertEqual({r["name"]: r["initializer"] for r in result["records"] if r["name"] in {"a", "b"}}, {"a": "1", "b": "2"})

    def test_macro_conditions_outside_containing_declaration(self):
        result = self.extract('#if FEATURE\nBLUE_DECLARE(Ship);\n#else\nBLUE_DECLARE(Other);\n#endif\n')
        uses = [r for r in result["records"] if r["kind"] == "macro_use"]
        self.assertEqual(len(uses), 2)
        self.assertEqual([r["conditions"][0]["directive"] if r["conditions"] else "" for r in uses], ["#if FEATURE", "#else"])

    def test_linkage_specializations_and_anonymous_namespaces(self):
        result = self.extract('extern "C" { int call(int); }\nnamespace { static int hidden; }\ntemplate<class T> struct Box { T value; };\ntemplate<> struct Box<int> { int value; };\ntemplate struct Box<double>;\nusing Alias = Box<int>;\nunion Value { int i; double d; };\n')
        self.assertEqual(result["diagnostics"], [])
        kinds = {r["kind"] for r in result["records"]}
        self.assertTrue({"linkage", "template", "explicit_instantiation", "alias", "union", "namespace"} <= kinds)

    def test_literals_and_macro_redefinitions_preserve_coordinates(self):
        source = '// café BLUE_CLASS(Fake)\nconst char* s = R"tag(BLUE_CLASS(Fake) class Pretend {}; )tag";\n#define VALUE 1\n#undef VALUE\n#define VALUE 2\nint real = VALUE;\n'
        result = self.extract(source)
        self.assertEqual(result["diagnostics"], [])
        self.assertNotIn("Fake", {r["name"] for r in result["records"]})
        self.assertEqual(len([r for r in result["records"] if r["kind"] == "macro_definition"]), 2)
        for r in result["records"]:
            start, end = r["source"]["start_byte"], r["source"]["end_byte"]
            self.assertEqual(r["spelling"], source.encode()[start:end].decode())


if __name__ == "__main__":
    unittest.main()
