---
title: PagerMaid-Pyro 存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: PagerMaid-Pyro
published: '2025-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sS-bXY5GKEd_lCcYvmG37BAGKrnZG2vb-fJ8MVvX2tEahaySmFviEZLU4fhQSpbIOGEbWuTnY_r7r77Jy3_iEN9AH2mYnylW
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/PagerMaid-Pyro%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/PagerMaid-Pyro%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Frun_sh%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-9239.html
- https://cn-sec.com/archives/4386426.html
- https://cn-sec.com/archives/4108916.html
- https://www.tutusec.com/1894.html
- http://update1.hillstonenet.com/support/IPS_Help/en/HTTP/339403.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# PagerMaid-Pyro 存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sS-bXY5GKEd_lCcYvmG37BAGKrnZG2vb-fJ8MVvX2tEahaySmFviEZLU4fhQSpbIOGEbWuTnY_r7r77Jy3_iEN9AH2mYnylW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：PagerMaid-Pyro
- **收录日期**：2025-05-29
- **PoC 状态**：Not yet public

## 描述

PagerMaid-Pyro 存在远程命令执行漏洞在 run_sh 接口中由于未做任何过滤导致未授权命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/PagerMaid-Pyro%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/PagerMaid-Pyro%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Frun_sh%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-9239.html
- https://cn-sec.com/archives/4386426.html
- https://cn-sec.com/archives/4108916.html
- https://www.tutusec.com/1894.html
- http://update1.hillstonenet.com/support/IPS_Help/en/HTTP/339403.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
