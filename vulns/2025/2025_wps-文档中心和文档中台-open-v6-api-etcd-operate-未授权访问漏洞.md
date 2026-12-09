---
title: WPS 文档中心和文档中台 /open/v6/api/etcd/operate 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问,HW-2025
vendor: ''
product: WPS
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hXv2m5lWPwYQ0P70M9shR6dEpvVBi2uU_f4uBBdu6d2OO8EsD_A2gzfvjVTdUxFQUJbK2FaDj_CUIgeT0l4ZYHwYVBfjPUv6HWTZUXfP757IMhakyr_heGPEeWIDpf-4
references:
- https://blog.csdn.net/murphysec/article/details/149433650
- https://blog.csdn.net/blue42/article/details/154058575
- https://blog.csdn.net/kmeans3miner/article/details/154629798
- https://zhi.oscs1024.com/43578.html
- https://cn-sec.com/archives/4268587.html
- https://www.gm7.org/archives/23629
- https://nosec.org/m/share/5898.html
- https://zone.ci/secarticles/wx/479949.html
- https://github.com/kk12-30/2025hvv
---

# WPS 文档中心和文档中台 /open/v6/api/etcd/operate 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hXv2m5lWPwYQ0P70M9shR6dEpvVBi2uU_f4uBBdu6d2OO8EsD_A2gzfvjVTdUxFQUJbK2FaDj_CUIgeT0l4ZYHwYVBfjPUv6HWTZUXfP757IMhakyr_heGPEeWIDpf-4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问,HW-2025
- **影响产品**：WPS
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

WPS 文档中心和文档中台是一款用于文档管理和协作的企业级解决方案。该系统的 /open/v6/api/etcd/operate 接口存在未授权访问漏洞，攻击者可以在未授权的情况下访问敏感信息，可能导致数据泄露或被进一步利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/murphysec/article/details/149433650
- https://blog.csdn.net/blue42/article/details/154058575
- https://blog.csdn.net/kmeans3miner/article/details/154629798
- https://zhi.oscs1024.com/43578.html
- https://cn-sec.com/archives/4268587.html
- https://www.gm7.org/archives/23629
- https://nosec.org/m/share/5898.html
- https://zone.ci/secarticles/wx/479949.html
- https://github.com/kk12-30/2025hvv
