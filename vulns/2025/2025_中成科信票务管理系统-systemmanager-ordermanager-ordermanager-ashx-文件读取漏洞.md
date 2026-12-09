---
title: 中成科信票务管理系统 /SystemManager/OrderManager/OrderManager.ashx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 中成科信票务管理系统
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Jwq1tHmP1lc_LjJASvvEZ-h4bdFfOcCWl11VNJR9PeEZhj02h3qjIuX_2J7EnGz9y5d62yOmguMQeQvW19wIjnm3IXYY9V-35ckBZoJI2PKncgic05-ePytEbk4dtF7iOBWXdHnJh-aKvw
references:
- https://cn-sec.com/archives/4651723.html
- https://www.ddpoc.com/DVB-2026-11177.html
- https://www.oscs1024.com/hd/MPS-stvy-f4ed
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/page/9
- https://ddpoc.com/
- https://github.com/eeeeeeeeee-code/POC
---

# 中成科信票务管理系统 /SystemManager/OrderManager/OrderManager.ashx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jwq1tHmP1lc_LjJASvvEZ-h4bdFfOcCWl11VNJR9PeEZhj02h3qjIuX_2J7EnGz9y5d62yOmguMQeQvW19wIjnm3IXYY9V-35ckBZoJI2PKncgic05-ePytEbk4dtF7iOBWXdHnJh-aKvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：中成科信票务管理系统
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

中成科信票务管理系统的 OrderManager.ashx 接口存在文件读取漏洞，攻击者可通过构造包含路径遍历的请求，利用 fileName 参数读取服务器上的敏感文件内容，如配置文件、数据库凭证等信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4651723.html
- https://www.ddpoc.com/DVB-2026-11177.html
- https://www.oscs1024.com/hd/MPS-stvy-f4ed
- https://cn-sec.com/archives/tag/%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96/page/9
- https://ddpoc.com/
- https://github.com/eeeeeeeeee-code/POC
