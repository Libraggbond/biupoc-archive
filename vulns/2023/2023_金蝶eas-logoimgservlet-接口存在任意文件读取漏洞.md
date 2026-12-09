---
title: 金蝶EAS logoImgServlet 接口存在任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 金蝶
product: 金蝶EAS
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c95YzRk8e5N2RjgyJ2xd-PhV3qJUy8NPQyVX0XZ3mWU3UcoL6UV3qfHZKFsglBfWSqHeOoBA2YXlWAqRI9kY3lfWaf0RzWs3qO_z0k8xHgPx2feTF5QppQ
references:
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-096179
- https://qkl.seebug.org/vuldb/ssvid-89336
- https://qkl.seebug.org/vuldb/ssvid-93799
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0127437
---

# 金蝶EAS logoImgServlet 接口存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c95YzRk8e5N2RjgyJ2xd-PhV3qJUy8NPQyVX0XZ3mWU3UcoL6UV3qfHZKFsglBfWSqHeOoBA2YXlWAqRI9kY3lfWaf0RzWs3qO_z0k8xHgPx2feTF5QppQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：金蝶EAS
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

该系统存在任意文件读取漏洞，type参数未过滤最终导致漏洞形成。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-096179
- https://qkl.seebug.org/vuldb/ssvid-89336
- https://qkl.seebug.org/vuldb/ssvid-93799
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0127437
