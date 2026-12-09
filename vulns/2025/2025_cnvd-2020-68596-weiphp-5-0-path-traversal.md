---
title: 'CNVD-2020-68596: WeiPHP 5.0 - Path Traversal'
cve: ''
severity: 高危
type: ''
vendor: ''
product: WeiPHP 5.0
published: '2025-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-PI2M-pZbm_terX-25d9rFIzOLqHeXGWc9MhFPkeTBuPWpawTUlK5g9sY_4dfcGIzJczswT7XxIBPthLUWn-DDZnJqQ
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-68596
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cnvd/2020/CNVD-2020-68596.yaml
- https://vulncheck.com/advisories/weiphp-path-traversal-file-read
- https://github.com/advisories/GHSA-r2vv-r3xx-x6mh
- https://nvd.nist.gov/vuln/detail/CVE-2025-34045
- https://peiqi.wgpsec.org/wiki/cms/WeiPHP/WeiPHP5.0%20download_imgage%20%E5%89%8D%E5%8F%B0%E6%96%87%E4%BB%B6%E4%BB%BB%E6%84%8F%E8%AF%BB%E5%8F%96%20CNVD-2020-68596.html
- https://zhuanlan.zhihu.com/p/464706022
- https://github.com/ping-0day/templates/blob/main/CNVD-2020-68596.yaml
- https://beaglesecurity.com/blog/vulnerability/weiphp-5-0-path-traversal.html
- https://github.com/emadshanab/goby-poc/blob/main/WeiPHP-Arbitrary-File-Read-(CNVD-2020-68596).json
---

# CNVD-2020-68596: WeiPHP 5.0 - Path Traversal

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-PI2M-pZbm_terX-25d9rFIzOLqHeXGWc9MhFPkeTBuPWpawTUlK5g9sY_4dfcGIzJczswT7XxIBPthLUWn-DDZnJqQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WeiPHP 5.0
- **收录日期**：2025-08-01
- **PoC 状态**：Not yet public

## 描述

WeiPHP 5.0 is susceptible to directory traversal attacks.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2020-68596
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cnvd/2020/CNVD-2020-68596.yaml
- https://vulncheck.com/advisories/weiphp-path-traversal-file-read
- https://github.com/advisories/GHSA-r2vv-r3xx-x6mh
- https://nvd.nist.gov/vuln/detail/CVE-2025-34045
- https://peiqi.wgpsec.org/wiki/cms/WeiPHP/WeiPHP5.0%20download_imgage%20%E5%89%8D%E5%8F%B0%E6%96%87%E4%BB%B6%E4%BB%BB%E6%84%8F%E8%AF%BB%E5%8F%96%20CNVD-2020-68596.html
- https://zhuanlan.zhihu.com/p/464706022
- https://github.com/ping-0day/templates/blob/main/CNVD-2020-68596.yaml
- https://beaglesecurity.com/blog/vulnerability/weiphp-5-0-path-traversal.html
- https://github.com/emadshanab/goby-poc/blob/main/WeiPHP-Arbitrary-File-Read-(CNVD-2020-68596).json
