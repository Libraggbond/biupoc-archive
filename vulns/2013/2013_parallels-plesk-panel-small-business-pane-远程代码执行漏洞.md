---
title: Parallels Plesk Panel/Small Business Pane 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Panel
published: '2013-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K7eaCBN60ziuob7dh5fbCyjAvgSqgHUs0668VUDWLUj-7pj8mi4Pv3nhky21IXfKON6LzbfbgofWpo9_JgI4gJWMLpH6is6q9Xn4gMkr9R8ydufEi0cC2Q
references:
- https://cve.imfht.com/detail/CVE-2013-4878
- https://www.exploit-db.com/exploits/25986
- https://www.infoworld.com/article/2275310/hacker-publishes-alleged-zero-day-remote-code-execution-exploit-for-older-plesk-versions-2.html
- https://www.hkcert.org/tc/security-bulletin/parallels-plesk-panel-arbitrary-php-code-execution-vulnerability
- https://avd.aliyun.com/detail?id=AVD-2013-4878
- https://www.tenable.com/plugins/nessus/66844
- https://www.hkcert.org/tc/blog/mass-website-compromise-arising-from-parallels-plesk-panel-vulnerabilities
- https://cve.imfht.com/detail/CVE-2011-4761
- https://www.hkcert.org/tc/security-bulletin/parallels-plesk-panel-multiple-vulnerabilities
- https://blogs.cisco.com/security/plesk-0-day-targets-web-servers
---

# Parallels Plesk Panel/Small Business Pane 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K7eaCBN60ziuob7dh5fbCyjAvgSqgHUs0668VUDWLUj-7pj8mi4Pv3nhky21IXfKON6LzbfbgofWpo9_JgI4gJWMLpH6is6q9Xn4gMkr9R8ydufEi0cC2Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Panel
- **收录日期**：2013-07-19
- **PoC 状态**：Not yet public

## 描述

Parallels Plesk Panel和Small Business Panel都是美国Parallels公司的产品。Parallels Plesk Panel是一套主机控制面板解决方案，该解决方案具有支持Web工具、内置虚拟化、客户体验等功能。Small Business Panel是一套交钥匙（Turn-Key）解决方案，该解决方案提供简化托管、管理在线业务、权限分配等功能。 基于UNIX平台Parallels Plesk Panel 9.0.x和9.2.x版本，基于UNIX平台上的Small Business Panel 10.x版本中的默认配置中存在远程代码执行漏洞，该漏洞源于程序对phppath没有正确执行ScriptAlias指令。远程攻击者可通过发送特制的请求利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2013-4878
- https://www.exploit-db.com/exploits/25986
- https://www.infoworld.com/article/2275310/hacker-publishes-alleged-zero-day-remote-code-execution-exploit-for-older-plesk-versions-2.html
- https://www.hkcert.org/tc/security-bulletin/parallels-plesk-panel-arbitrary-php-code-execution-vulnerability
- https://avd.aliyun.com/detail?id=AVD-2013-4878
- https://www.tenable.com/plugins/nessus/66844
- https://www.hkcert.org/tc/blog/mass-website-compromise-arising-from-parallels-plesk-panel-vulnerabilities
- https://cve.imfht.com/detail/CVE-2011-4761
- https://www.hkcert.org/tc/security-bulletin/parallels-plesk-panel-multiple-vulnerabilities
- https://blogs.cisco.com/security/plesk-0-day-targets-web-servers
