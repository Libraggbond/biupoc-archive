#!/usr/bin/env python3
"""Crawl every BiuPoC /ti/<token> detail page into a local raw-HTML cache.

Resumable: existing cache files are skipped, so re-running only fills gaps.
"""
import asyncio
import os
import random
import sys

import httpx

BASE = "https://poc.biu.life"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, os.environ.get("CACHE_DIR", "cache"))
URLS = os.path.join(ROOT, "urls.txt")
CONCURRENCY = int(os.environ.get("CONC", "24"))
# The host env carries NO_PROXY entries such as "[::1]" that httpx cannot parse,
# so proxy configuration is read explicitly and trust_env is disabled.
PROXY = (
    os.environ.get("HTTPS_PROXY")
    or os.environ.get("https_proxy")
    or os.environ.get("HTTP_PROXY")
    or os.environ.get("http_proxy")
)
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def token_of(url: str) -> str:
    return url.rstrip("/").rsplit("/", 1)[-1]


async def fetch(client, sem, url, stats, lock):
    path = os.path.join(CACHE, token_of(url) + ".html")
    if os.path.exists(path) and os.path.getsize(path) > 2000:
        async with lock:
            stats["skip"] += 1
        return
    for attempt in range(4):
        try:
            async with sem:
                r = await client.get(url, follow_redirects=True)
            if r.status_code == 200 and len(r.content) > 2000:
                tmp = path + ".part"
                with open(tmp, "wb") as fh:
                    fh.write(r.content)
                os.replace(tmp, path)
                async with lock:
                    stats["ok"] += 1
                return
            if r.status_code in (429, 403, 500, 502, 503, 504):
                await asyncio.sleep(2 * (attempt + 1) + random.random())
                continue
            async with lock:
                stats["bad"] += 1
                stats.setdefault("bad_codes", {}).setdefault(str(r.status_code), 0)
                stats["bad_codes"][str(r.status_code)] += 1
                with open(os.path.join(ROOT, "bad_urls.log"), "a") as fh:
                    fh.write(f"{r.status_code} {url}\n")
            return
        except Exception as exc:  # noqa: BLE001
            if attempt == 3:
                async with lock:
                    stats["err"] += 1
                    with open(os.path.join(ROOT, "bad_urls.log"), "a") as fh:
                        fh.write(f"ERR {type(exc).__name__} {url}\n")
                return
            await asyncio.sleep(1.5 * (attempt + 1) + random.random())


async def main():
    os.makedirs(CACHE, exist_ok=True)
    urls = [u.strip() for u in open(URLS) if u.strip().startswith("http")]
    print(f"targets: {len(urls)} concurrency={CONCURRENCY}", flush=True)
    sem = asyncio.Semaphore(CONCURRENCY)
    lock = asyncio.Lock()
    stats = {"ok": 0, "skip": 0, "bad": 0, "err": 0}
    limits = httpx.Limits(max_connections=CONCURRENCY + 8, max_keepalive_connections=CONCURRENCY)
    headers = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml", "Accept-Language": "en-US,en;q=0.9"}
    async with httpx.AsyncClient(
        http2=True, limits=limits, timeout=40, headers=headers, trust_env=False, proxy=PROXY
    ) as client:
        tasks = []
        for i, u in enumerate(urls):
            tasks.append(asyncio.create_task(fetch(client, sem, u, stats, lock)))
            if len(tasks) >= 400:
                await asyncio.gather(*tasks)
                tasks = []
                done = stats["ok"] + stats["skip"] + stats["bad"] + stats["err"]
                print(
                    f"[{done}/{len(urls)}] ok={stats['ok']} skip={stats['skip']} "
                    f"bad={stats['bad']} err={stats['err']} {stats.get('bad_codes','')}",
                    flush=True,
                )
        if tasks:
            await asyncio.gather(*tasks)
    print(f"DONE {stats}", flush=True)


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
