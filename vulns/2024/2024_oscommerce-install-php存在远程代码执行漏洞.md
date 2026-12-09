---
title: osCommerce install.php存在远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: oscommerce
product: osCommerce
published: '2024-05-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e_CUB87RYgQ5R_j7U3qDi3DywWSM2JeZFWl4kyKKiNm18qmeozBuQ2jMQ3yyrCJHnGAVGAMltc25X99V0vRGPwANRQr5KgAOYAQfoQY0yw
references:
- https://www.ddpoc.com/DVB-2024-7073.html
---

# osCommerce install.php存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e_CUB87RYgQ5R_j7U3qDi3DywWSM2JeZFWl4kyKKiNm18qmeozBuQ2jMQ3yyrCJHnGAVGAMltc25X99V0vRGPwANRQr5KgAOYAQfoQY0yw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：osCommerce
- **收录日期**：2024-05-08
- **PoC 状态**：Not yet public

## 描述

osCommerce是一个由自由软件开发社团开发并维护的在线商店解决方案。由于遵循开源软件开发和发布协议，它可以自由下载、安装和使用，并可以根据需要进行修改和发布。osCommerce2.3.4.1容易受到通过install.php执行远程代码的影响。远程攻击者可以将PHP代码插入db_database参数，然后使用configure.php页读取命令的执行输出。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7073.html
