import importlib
import json
from importlib.resources import files

import fetpype
from fetpype.workflows.utils import (
    get_default_config_path,
    get_default_parser,
    init_and_load_cfg,
)


MODULES = [
    "fetpype.nodes",
    "fetpype.nodes.dhcp",
    "fetpype.nodes.preprocessing",
    "fetpype.nodes.reconstruction",
    "fetpype.nodes.segmentation",
    "fetpype.nodes.surface_extraction",
    "fetpype.nodes.utils",
    "fetpype.pipelines",
    "fetpype.pipelines.full_pipeline",
    "fetpype.utils",
    "fetpype.utils.logging",
    "fetpype.utils.utils_bids",
    "fetpype.utils.utils_docker",
    "fetpype.workflows",
    "fetpype.workflows.pipeline_fet",
    "fetpype.workflows.pipeline_rec",
    "fetpype.workflows.pipeline_seg",
    "fetpype.workflows.pipeline_surf",
    "fetpype.workflows.utils",
]

CONFIG_RESOURCES = [
    "default_docker.yaml",
    "default_sg.yaml",
    "example_sg_marseille.yaml",
    "preprocessing/default.yaml",
    "reconstruction/nesvor.yaml",
    "reconstruction/niftymic.yaml",
    "reconstruction/postprocessing.yaml",
    "reconstruction/svrtk.yaml",
    "segmentation/bounti.yaml",
    "segmentation/fetalsynthseg.yaml",
    "surface/surfpype.yaml",
]


def test_public_package_interface():
    assert fetpype.__version__ != "unknown"
    assert "nesvor" in fetpype.VALID_RECONSTRUCTION
    assert "bounti" in fetpype.VALID_SEGMENTATION
    assert "fetalsynthseg" in fetpype.VALID_SEGMENTATION
    assert "surfpype" in fetpype.VALID_SURFACE


def test_all_runtime_modules_are_importable():
    for module in MODULES:
        assert importlib.import_module(module)


def test_json_resources_are_packaged():
    resources = files("fetpype.utils")
    for filename in ("subs.json", "regex_subs.json"):
        with resources.joinpath(filename).open(encoding="utf-8") as stream:
            assert isinstance(json.load(stream), dict)


def test_all_config_resources_are_packaged():
    resources = files("fetpype").joinpath("configs")
    for relative_path in CONFIG_RESOURCES:
        resource = resources
        for path_part in relative_path.split("/"):
            resource = resource.joinpath(path_part)
        assert resource.is_file(), relative_path


def test_packaged_default_config():
    config_path = get_default_config_path()
    default_config = files("fetpype").joinpath(
        "configs", "default_docker.yaml"
    )
    assert default_config.is_file()

    cfg = init_and_load_cfg(config_path)
    assert cfg.container == "docker"
    assert cfg.reconstruction.pipeline == "nesvor"
    assert cfg.reconstruction.postprocessing.clamp_intensity.enabled
    assert cfg.segmentation.pipeline == "bounti"
    assert cfg.surface.pipeline == "surfpype"


def test_default_parser_uses_packaged_config():
    parser = get_default_parser("test")
    args = parser.parse_args(["--data", "/input", "--out", "/output"])
    assert args.cfg_path == get_default_config_path()
