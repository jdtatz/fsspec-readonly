from errno import EROFS

from fsspec import filesystem
from fsspec.asyn import AsyncFileSystem


class ReadOnlyFileSystem(AsyncFileSystem):
    """Read-only filesystem

    This class implements a read-only filesystem-wrapper. It delegates all read
    operations to the wrapped filesystem, and raises `OSError(EROFS)` for
    all write operations.
    """

    protocol = "ro"

    def __init__(
        self,
        fs=None,
        target_protocol=None,
        target_options=None,
        **storage_options,
    ):
        """
        Parameters
        ----------
        fs: AbstractFileSystem
            An instantiated filesystem to wrap.
        target_protocol, target_options:
            if fs is none, construct it from these
        """
        super().__init__(**storage_options)
        if fs is None:
            fs = filesystem(protocol=target_protocol, **(target_options or {}))

        if self.asynchronous and not fs.async_impl:
            raise ValueError("can't use asynchronous with non-async fs")

        if fs.async_impl and self.asynchronous != fs.asynchronous:
            raise ValueError("both rofs and fs should be in the same sync/async mode")

        self.fs = fs

    @property
    def fsid(self):
        return f"ro_{self.fs.fsid}"

    @property
    def sep(self):
        return self.fs.sep

    @property
    def loop(self):
        return self.fs.loop

    async def set_session(self, *args, **kwargs):
        return await self.fs.set_session(*args, **kwargs)

    async def _rm_file(self, path, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    def rm_file(self, path, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    async def _rm(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    def rm(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    async def _cp_file(self, path1, path2, **kwargs):
        raise OSError(EROFS, "Read-only file system", path1, None, path2)

    def cp_file(self, path1, path2, **kwargs):
        raise OSError(EROFS, "Read-only file system", path1, None, path2)

    async def _copy(self, path1, path2, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path1, None, path2)

    def copy(self, path1, path2, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path1, None, path2)

    async def _pipe(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    def pipe(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    async def _pipe_file(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    def pipe_file(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    async def _cat_file(self, path, *args, **kwargs):
        return await self.fs._cat_file(path, *args, **kwargs)

    def cat_file(self, path, *args, **kwargs):
        return self.fs.cat_file(path, *args, **kwargs)

    async def _cat(self, path, *args, **kwargs):
        return await self.fs._cat(path, *args, **kwargs)

    def cat(self, path, *args, **kwargs):
        return self.fs.cat(path, *args, **kwargs)

    async def _cat_ranges(self, *args, **kwargs):
        return await self.fs._cat_ranges(*args, **kwargs)

    def cat_ranges(self, *args, **kwargs):
        return self.fs.cat_ranges(*args, **kwargs)

    async def _put_file(self, lpath, rpath, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", lpath, None, rpath)

    def put_file(self, lpath, rpath, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", lpath, None, rpath)

    async def _put(self, lpath, rpath, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", lpath, None, rpath)

    def put(self, lpath, rpath, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", lpath, None, rpath)

    async def _get_file(self, rpath, lpath, **kwargs):
        return await self.fs._get_file(rpath, lpath, **kwargs)

    def get_file(self, rpath, lpath, **kwargs):
        return self.fs.get_file(rpath, lpath, **kwargs)

    async def _get(self, rpath, *args, **kwargs):
        return await self.fs._get(rpath, *args, **kwargs)

    def get(self, rpath, *args, **kwargs):
        return self.fs.get(rpath, *args, **kwargs)

    async def _isfile(self, path):
        return await self.fs._isfile(path)

    def isfile(self, path):
        return self.fs.isfile(path)

    async def _isdir(self, path):
        return await self.fs._isdir(path)

    def isdir(self, path):
        return self.fs.isdir(path)

    async def _size(self, path):
        return await self.fs._size(path)

    def size(self, path):
        return self.fs.size(path)

    async def _sizes(self, *args, **kwargs):
        return await self.fs._sizes(*args, **kwargs)

    def sizes(self, *args, **kwargs):
        return self.fs.sizes(*args, **kwargs)

    async def _exists(self, path):
        return await self.fs._exists(path)

    def exists(self, path):
        return self.fs.exists(path)

    async def _info(self, path, **kwargs):
        return await self.fs._info(path, **kwargs)

    def info(self, path, **kwargs):
        return self.fs.info(path, **kwargs)

    async def _ls(self, path, detail=True, **kwargs):
        return await self.fs._ls(path, detail=detail, **kwargs)

    def ls(self, path, detail=True, **kwargs):
        return self.fs.ls(path, detail=detail, **kwargs)

    async def _walk(self, path, *args, **kwargs):
        async for root, dirs, files in self.fs._walk(path, *args, **kwargs):
            yield root, dirs, files

    def walk(self, path, *args, **kwargs):
        return self.fs.walk(path, *args, **kwargs)

    async def _glob(self, path, **kwargs):
        return await self.fs._glob(path, **kwargs)

    def glob(self, path, **kwargs):
        return self.fs.glob(path, **kwargs)

    async def _du(self, path, *args, **kwargs):
        return await self.fs._du(path, *args, **kwargs)

    def du(self, path, *args, **kwargs):
        return self.fs.du(path, *args, **kwargs)

    async def _find(self, path, *args, **kwargs):
        return await self.fs._find(path, *args, **kwargs)

    def find(self, path, *args, **kwargs):
        return self.fs.find(path, *args, **kwargs)

    async def _expand_path(self, path, *args, **kwargs):
        return await self.fs._expand_path(path, *args, **kwargs)

    def expand_path(self, path, *args, **kwargs):
        return self.fs.expand_path(path, *args, **kwargs)

    async def _mkdir(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    def mkdir(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    async def _makedirs(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    def makedirs(self, path, *args, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    def rmdir(self, path):
        raise OSError(EROFS, "Read-only file system", path)

    def mv(self, path1, path2, **kwargs):
        raise OSError(EROFS, "Read-only file system", path1, None, path2)

    def touch(self, path, **kwargs):
        raise OSError(EROFS, "Read-only file system", path)

    def created(self, path):
        return self.fs.created(path)

    def modified(self, path):
        return self.fs.modified(path)

    def sign(self, path, *args, **kwargs):
        return self.fs.sign(path, *args, **kwargs)

    def __repr__(self):
        return f"{self.__class__.__qualname__}(fs={self.fs!r})"

    def open(self, path, mode: str = "rb", *args, **kwargs):
        if mode not in ("r", "rb", "rt"):
            raise OSError(EROFS, "Read-only file system", path)
        return self.fs.open(path, mode, *args, **kwargs)

    async def open_async(self, path, mode: str = "rb", *args, **kwargs):
        if mode not in ("r", "rb", "rt"):
            raise OSError(EROFS, "Read-only file system", path)
        return await self.fs.open_async(path, mode, *args, **kwargs)
