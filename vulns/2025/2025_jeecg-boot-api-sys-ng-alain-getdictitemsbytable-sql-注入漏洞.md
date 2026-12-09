---
title: Jeecg-boot /api/sys/ng-alain/getDictItemsByTable SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: jeecg
product: Jeecg-boot
published: '2025-07-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wWSmwptKuUbiygClhWC1TBAymCbaPJJc-CJYM84LtvnmmYtuBcGg6NwwsAo6E6zOv-elwqnGZsO1_k4lX1XTBqzq5_9rHhUi0SMW0qx7PqCYWaDidkjCGWlw
references:
- https://developer.aliyun.com/article/1505047
- https://buaq.net/go-208054.html
- https://github.com/jisi-001/CVE-2024-48307POC
- https://cn-sec.com/archives/3351668.html
- https://www.ddpoc.com/DVB-2024-8254.html
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://github.com/emadshanab/goby-POC3/blob/master/jeecg-boot/jeecgboot_getDictItemsByTable_sql.py
- https://cn-sec.com/archives/4338696.html
---

# Jeecg-boot /api/sys/ng-alain/getDictItemsByTable SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wWSmwptKuUbiygClhWC1TBAymCbaPJJc-CJYM84LtvnmmYtuBcGg6NwwsAo6E6zOv-elwqnGZsO1_k4lX1XTBqzq5_9rHhUi0SMW0qx7PqCYWaDidkjCGWlw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：Jeecg-boot
- **收录日期**：2025-07-21
- **PoC 状态**：Not yet public

## 描述

Jeecg-boot是一款企业级低代码开发平台，提供快速开发和敏捷交付的能力。其 /api/sys/ng-alain/getDictItemsByTable 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL语句，未经授权访问或篡改数据库中的敏感数据，导致数据泄露或破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://developer.aliyun.com/article/1505047
- https://buaq.net/go-208054.html
- https://github.com/jisi-001/CVE-2024-48307POC
- https://cn-sec.com/archives/3351668.html
- https://www.ddpoc.com/DVB-2024-8254.html
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://github.com/emadshanab/goby-POC3/blob/master/jeecg-boot/jeecgboot_getDictItemsByTable_sql.py
- https://cn-sec.com/archives/4338696.html
