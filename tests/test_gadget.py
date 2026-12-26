import gadget


def test_formatos():
    assert gadget.fmt(None, "%") == "--%"
    assert gadget.fmt(41.6, "%") == "42%"
    assert gadget.fmt_rate(None) == "--"
    assert gadget.fmt_rate(512) == "512B"
    assert gadget.fmt_rate(2048) == "2K"
    assert gadget.fmt_rate(3 * 1024**2) == "3.0M"


def test_color_no_se_sale_de_rango():
    assert gadget.color_gradient(None, 0, 100) == gadget.FG_LABEL
    assert gadget.color_gradient(-5, 0, 100) == gadget.color_gradient(0, 0, 100) == "#00dc3c"
    assert gadget.color_gradient(500, 0, 100) == gadget.color_gradient(100, 0, 100) == "#ff003c"


def test_configuracion_danada_no_rompe(tmp_path, monkeypatch):
    ruta = tmp_path / "config.json"
    monkeypatch.setattr(gadget, "CONFIG_PATH", str(ruta))
    assert gadget.load_config() == {}
    gadget.save_config(alpha=0.6)
    assert gadget.load_config() == {"alpha": 0.6}
    ruta.write_text("{roto", encoding="utf-8")
    assert gadget.load_config() == {}
