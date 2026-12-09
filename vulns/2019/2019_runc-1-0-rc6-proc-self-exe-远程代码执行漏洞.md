---
title: RUNC < 1.0-RC6 /PROC/SELF/EXE 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: RUNC
published: '2019-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eG4esClHInt4-rrZkH85pjMhuijRS4LABCH72Yd2-k4SDXE52pFkyf__ffur5hL1o1B7jzSkmYWphKdL6OxD8STUAuYohnkAsXH2l-F-pRjQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2019-5736
- https://github.com/advisories/GHSA-gxmr-w5mj-v8hh
- https://unit42.paloaltonetworks.com/breaking-docker-via-runc-explaining-cve-2019-5736/
- https://www.exploit-db.com/exploits/46369
- https://www.exploit-db.com/exploits/46359
- https://blog.dragonsector.pl/2019/02/cve-2019-5736-escape-from-docker-and.html
- https://aws.amazon.com/blogs/compute/anatomy-of-cve-2019-5736-a-runc-container-escape/
- https://tari.moe/article/2023/CVE-2019-5736
- https://www.dosec.cn/product/76.html
- https://cloud.tencent.com/developer/article/2161414
- https://saucer-man.com/information_security/547.html
- https://m4p1e.com/2019/09/24/CVE-2019-5736/
---

# RUNC < 1.0-RC6 /PROC/SELF/EXE 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eG4esClHInt4-rrZkH85pjMhuijRS4LABCH72Yd2-k4SDXE52pFkyf__ffur5hL1o1B7jzSkmYWphKdL6OxD8STUAuYohnkAsXH2l-F-pRjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：RUNC
- **收录日期**：2019-02-12
- **PoC 状态**：Not yet public

## 描述

Docker、containerd或者其他基于runc的容器在运行时存在安全漏洞，攻击者可以通过特定的容器镜像或者exec操作获取到宿主机runc执行时的文件句柄并修改掉runc的二进制文件，从而获取到宿主机的root执行权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2019-5736
- https://github.com/advisories/GHSA-gxmr-w5mj-v8hh
- https://unit42.paloaltonetworks.com/breaking-docker-via-runc-explaining-cve-2019-5736/
- https://www.exploit-db.com/exploits/46369
- https://www.exploit-db.com/exploits/46359
- https://blog.dragonsector.pl/2019/02/cve-2019-5736-escape-from-docker-and.html
- https://aws.amazon.com/blogs/compute/anatomy-of-cve-2019-5736-a-runc-container-escape/
- https://tari.moe/article/2023/CVE-2019-5736
- https://www.dosec.cn/product/76.html
- https://cloud.tencent.com/developer/article/2161414
- https://saucer-man.com/information_security/547.html
- https://m4p1e.com/2019/09/24/CVE-2019-5736/
