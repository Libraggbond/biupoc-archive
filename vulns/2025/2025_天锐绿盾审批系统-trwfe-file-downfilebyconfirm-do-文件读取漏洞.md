---
title: 天锐绿盾审批系统 /trwfe/file/downFileByconfirm.do 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l3qUYYwUWn1UgMMB46mjNjiddtbLg5n6G0wKVsPb4gx2HtVPCwBHvixEqI1VZlxEzJE-cDH2NrrDvHk5ACByqkkOCL4qixprbFci-WIp0O7jqt6LldGGvT2ky2wG7cY57lGYVXeUEw
references:
- https://mrxn.net/jswz/trwfe-downFileByconfirm-file-read.html
- https://www.ddpoc.com/DVB-2025-10351.html
- https://cn-sec.com/archives/4832059.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
---

# 天锐绿盾审批系统 /trwfe/file/downFileByconfirm.do 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l3qUYYwUWn1UgMMB46mjNjiddtbLg5n6G0wKVsPb4gx2HtVPCwBHvixEqI1VZlxEzJE-cDH2NrrDvHk5ACByqkkOCL4qixprbFci-WIp0O7jqt6LldGGvT2ky2wG7cY57lGYVXeUEw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统的/trwfe/file/downFileByconfirm.do接口存在文件读取漏洞，攻击者可通过构造包含绝对路径的dstPath参数，发送POST请求读取服务器上的敏感文件，如系统配置文件和凭证信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-downFileByconfirm-file-read.html
- https://www.ddpoc.com/DVB-2025-10351.html
- https://cn-sec.com/archives/4832059.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
