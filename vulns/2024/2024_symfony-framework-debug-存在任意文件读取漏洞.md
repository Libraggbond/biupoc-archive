---
title: Symfony framework debug 存在任意文件读取漏洞
cve: ''
severity: ''
type: 文件包含
vendor: ''
product: Symfony framework
published: '2024-08-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VBt_j3hlOx_eUCYtAGxDiUiMKT6F-OTcIP2qlCwAz1HJHfPykf5-xTjEiOlAssTXxcLvvZfwAVvkPXcn0NsV5unf4MRZEkL77mPHZFE8hJ0B
references:
- https://github.com/emadshanab/goby-poc/blob/main/Symfony-framework-debug-Local-File-Inclusion.json
- https://medium.com/@p.ra.dee.p_0xx01/bug-multiple-vulnerabilities-in-symfony-profiler-debug-mode-a81c385c9728
- https://blog.csdn.net/kk1234/article/details/155045013
- https://infosecwriteups.com/how-i-was-able-to-find-multiple-vulnerabilities-of-a-symfony-web-framework-web-application-2b82cd5de144
- https://www.vaadata.com/en/blog/symfony-security-best-practices-vulnerabilities-and-attacks/
- https://www.leavesongs.com/PENETRATION/edusoho-debug-user-information-disclose.html
- https://pentest-tools.com/vulnerabilities-exploits/symfony-profiler-remote-access-via-injected-arguments_23822
- https://www.acunetix.com/vulnerabilities/web/symfony-debug-mode-enabled/
- https://blog.lexfo.fr/symfony-secret-fragment.html
- https://blog.nollium.com/cve-2024-50340-remote-access-to-symfony-profiler-via-injected-arguments-d2f14b4f6ad7
- https://www.invicti.com/web-application-vulnerabilities/symfony-web-debug-toolbar
---

# Symfony framework debug 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VBt_j3hlOx_eUCYtAGxDiUiMKT6F-OTcIP2qlCwAz1HJHfPykf5-xTjEiOlAssTXxcLvvZfwAVvkPXcn0NsV5unf4MRZEkL77mPHZFE8hJ0B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **漏洞类型**：文件包含
- **影响产品**：Symfony framework
- **收录日期**：2024-08-02
- **PoC 状态**：Not yet public

## 描述

web应用程序使用Symfony框架。Symfony调试模式启用。调试模式应该在生产环境中关闭，因为它会导致有关web应用程序的敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/emadshanab/goby-poc/blob/main/Symfony-framework-debug-Local-File-Inclusion.json
- https://medium.com/@p.ra.dee.p_0xx01/bug-multiple-vulnerabilities-in-symfony-profiler-debug-mode-a81c385c9728
- https://blog.csdn.net/kk1234/article/details/155045013
- https://infosecwriteups.com/how-i-was-able-to-find-multiple-vulnerabilities-of-a-symfony-web-framework-web-application-2b82cd5de144
- https://www.vaadata.com/en/blog/symfony-security-best-practices-vulnerabilities-and-attacks/
- https://www.leavesongs.com/PENETRATION/edusoho-debug-user-information-disclose.html
- https://pentest-tools.com/vulnerabilities-exploits/symfony-profiler-remote-access-via-injected-arguments_23822
- https://www.acunetix.com/vulnerabilities/web/symfony-debug-mode-enabled/
- https://blog.lexfo.fr/symfony-secret-fragment.html
- https://blog.nollium.com/cve-2024-50340-remote-access-to-symfony-profiler-via-injected-arguments-d2f14b4f6ad7
- https://www.invicti.com/web-application-vulnerabilities/symfony-web-debug-toolbar
