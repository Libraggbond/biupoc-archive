---
title: NGINX ngx_http_rewrite_module 堆缓冲区溢出漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: f5
product: NGINX
published: '2026-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H9mX6KiRge08hSX20z9XFF4sXAmfweE0vlTVG7yUOOPuhGar-HPzPoDoXrAUEhdDLY2IgL2No_izDt-dUeT0MSk4qJXcuyIyDmhXbF28rCJT
references:
- https://cloud.tencent.com/document/product/1397/131617
- https://seclists.org/oss-sec/2026/q2/519
- https://thehackernews.com/2026/05/18-year-old-nginx-rewrite-module-flaw.html
- https://my.f5.com/manage/s/article/K000161019
- https://www.ionix.io/threat-center/cve-2026-42945/
- https://depthfirst.com/nginx-rift
- https://zhuanlan.zhihu.com/p/2038365279097509567
- https://www.nodeseek.com/post-731159-1
- https://explore.alas.aws.amazon.com/CVE-2026-42945.html
- https://nvd.nist.gov/vuln/detail/CVE-2026-42945
---

# NGINX ngx_http_rewrite_module 堆缓冲区溢出漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H9mX6KiRge08hSX20z9XFF4sXAmfweE0vlTVG7yUOOPuhGar-HPzPoDoXrAUEhdDLY2IgL2No_izDt-dUeT0MSk4qJXcuyIyDmhXbF28rCJT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：NGINX
- **收录日期**：2026-05-15
- **PoC 状态**：Not yet public

## 描述

NGINXngx_http_rewrite_module堆缓冲区溢出漏洞。该漏洞在rewrite指令后继续使用rewrite、if或set指令，并结合未命名PCRE捕获组（如$1、$2）及包含问号（?）的替换字符串时触发。攻击者可通过构造特定HTTP请求，导致NGINXWorker进程发生Heap-based BufferOverflow，进而引发Worker进程崩溃与服务重启，造成拒绝服务（DoS）影响。在禁用ASLR的系统环境下，攻击者还可能进一步实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/document/product/1397/131617
- https://seclists.org/oss-sec/2026/q2/519
- https://thehackernews.com/2026/05/18-year-old-nginx-rewrite-module-flaw.html
- https://my.f5.com/manage/s/article/K000161019
- https://www.ionix.io/threat-center/cve-2026-42945/
- https://depthfirst.com/nginx-rift
- https://zhuanlan.zhihu.com/p/2038365279097509567
- https://www.nodeseek.com/post-731159-1
- https://explore.alas.aws.amazon.com/CVE-2026-42945.html
- https://nvd.nist.gov/vuln/detail/CVE-2026-42945
