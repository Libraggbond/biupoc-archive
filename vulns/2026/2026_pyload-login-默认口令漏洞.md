---
title: PyLoad /login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: pyload
product: PyLoad
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/66mYbRoTMFSh8LNH-BE65ELrH9XmdVUKFqqE-MqvwCmbascYupUt85O9d-RFTW_9ZTnDckXgRR4lqF0
references:
- https://www.tenable.com/plugins/was/114979
- https://medium.com/@tipstosecure/pyloader-proving-ground-offsec-3ec6eb36d8bb
- https://docs.linuxserver.io/deprecated_images/docker-pyload/
- https://github.com/pyload/pyload/security
- https://www.exploit-db.com/exploits/51532
- https://baishya.xyz/posts/pyload-cves/
- https://ethicalhacking.uk/cve-2024-22416-csrf-vulnerability-in-pyload-pyload-ng/
- https://github.com/advisories/GHSA-ghmw-rwh8-6qmr
---

# PyLoad /login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/66mYbRoTMFSh8LNH-BE65ELrH9XmdVUKFqqE-MqvwCmbascYupUt85O9d-RFTW_9ZTnDckXgRR4lqF0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：PyLoad
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

PyLoad是一款开源的轻量级下载管理器，由PyLoad社区开发和维护，支持HTTP、FTP、在线存储和流媒体等多种下载协议，提供链接解析、Captcha自动识别、插件扩展、下载队列管理、带宽限制和远程管理界面等核心功能，广泛应用于个人文件下载管理和NAS存储设备的下载任务调度场景。PyLoad默认管理员凭据为pyload:pyload，攻击者可利用该默认凭据登录Web管理界面，控制下载任务、查看下载历史记录、修改服务器配置，造成信息泄露和安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/plugins/was/114979
- https://medium.com/@tipstosecure/pyloader-proving-ground-offsec-3ec6eb36d8bb
- https://docs.linuxserver.io/deprecated_images/docker-pyload/
- https://github.com/pyload/pyload/security
- https://www.exploit-db.com/exploits/51532
- https://baishya.xyz/posts/pyload-cves/
- https://ethicalhacking.uk/cve-2024-22416-csrf-vulnerability-in-pyload-pyload-ng/
- https://github.com/advisories/GHSA-ghmw-rwh8-6qmr
