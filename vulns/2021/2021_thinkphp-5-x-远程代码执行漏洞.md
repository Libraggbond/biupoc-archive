---
title: ThinkPHP 5.x 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: php
product: PHP
published: '2021-12-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SsW5bu5hzDKnemHMK1F2-bJMPHmo0FGzJBW2G91bbNKFyGSsQy5eEZAjLNjfb7ZbUhomws09GMcM6E2fc25x5w
references:
- https://learnku.com/articles/21227
- https://blog.csdn.net/qq_67473072/article/details/131696323
- https://cloud.tencent.com/developer/article/2348158
- https://www.cnblogs.com/backlion/p/10106676.html
- https://blog.nsfocus.net/thinkphp-full-version-rce-vulnerability-analysis/
- https://rushb.pro/article/tp5-rce
- https://co0ontty.github.io/2019/08/12/thinkphp_5_rce.html
- https://www.exploit-db.com/exploits/46150
- https://nvd.nist.gov/vuln/detail/cve-2018-20062
- https://nsfocusglobal.com/thinkphp-5-x-remote-code-execution-vulnerability-threat-alert/
- https://www.acunetix.com/vulnerabilities/web/thinkphp-v5-0-22-5-1-29-remote-code-execution-vulnerability/
- https://github.com/vulhub/vulhub/blob/master/thinkphp/5.0.23-rce/README.md
- https://blog.thinkphp.cn/869075
- https://y4er.com/posts/thinkphp5-rce/
- https://github.com/top-think/framework/commit/b797d72352e6b4eb0e11b6bc2a2ef25907b7756f
---

# ThinkPHP 5.x 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SsW5bu5hzDKnemHMK1F2-bJMPHmo0FGzJBW2G91bbNKFyGSsQy5eEZAjLNjfb7ZbUhomws09GMcM6E2fc25x5w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：PHP
- **收录日期**：2021-12-21
- **PoC 状态**：Not yet public

## 描述

ThinkPHP 官方 2018 年 12 月 9 日发布重要的安全更新，修复了一个严重的远程代码执行漏洞。该更新主要涉及一个安全更新，由于框架对控制器名没有进行足够的检测会导致在没有开启强制路由的情况下可能的 getshell 漏洞，受影响的版本包括 5.0 和 5.1 版本，推荐尽快更新到最新版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learnku.com/articles/21227
- https://blog.csdn.net/qq_67473072/article/details/131696323
- https://cloud.tencent.com/developer/article/2348158
- https://www.cnblogs.com/backlion/p/10106676.html
- https://blog.nsfocus.net/thinkphp-full-version-rce-vulnerability-analysis/
- https://rushb.pro/article/tp5-rce
- https://co0ontty.github.io/2019/08/12/thinkphp_5_rce.html
- https://www.exploit-db.com/exploits/46150
- https://nvd.nist.gov/vuln/detail/cve-2018-20062
- https://nsfocusglobal.com/thinkphp-5-x-remote-code-execution-vulnerability-threat-alert/
- https://www.acunetix.com/vulnerabilities/web/thinkphp-v5-0-22-5-1-29-remote-code-execution-vulnerability/
- https://github.com/vulhub/vulhub/blob/master/thinkphp/5.0.23-rce/README.md
- https://blog.thinkphp.cn/869075
- https://y4er.com/posts/thinkphp5-rce/
- https://github.com/top-think/framework/commit/b797d72352e6b4eb0e11b6bc2a2ef25907b7756f
