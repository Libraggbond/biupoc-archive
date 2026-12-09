---
title: 易捷OA协同办公软件 ShowPic 任意文件读取漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: ''
product: 易捷OAShowPic
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/L3px4ERX0ad3V2EvF9n1ebFXGJ9B2KvGwwgnJs5LdmGiL7zuvmCvZTfbXy8eNar-1nTP8X5xEUchrb-VEtLT7Jkyecm2cCWTNRYl3Qruc2TvlGu4GwE
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%93%E6%8D%B7OA/%E6%98%93%E6%8D%B7OA%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E8%BD%AF%E4%BB%B6ShowPic%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://www.secevery.com/toBugInfo?id=1821006769128906753
- https://www.ddpoc.com/DVB-2024-7799.html
- https://cn-sec.com/archives/3068791.html
- https://cn-sec.com/archives/3035371.html
- https://blog.csdn.net/u010025272/article/details/135430716
- https://github.com/eeeeeeeeee-code/POC
- https://gitea.com/Run0nceEx/POC
- https://vip.bdziyi.com/11496/
- http://www.wwlib.cn/index.php/artread/artid/13384.html
---

# 易捷OA协同办公软件 ShowPic 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/L3px4ERX0ad3V2EvF9n1ebFXGJ9B2KvGwwgnJs5LdmGiL7zuvmCvZTfbXy8eNar-1nTP8X5xEUchrb-VEtLT7Jkyecm2cCWTNRYl3Qruc2TvlGu4GwE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：易捷OAShowPic
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

易捷OA存在任意文件读取漏洞。此漏洞是由于ShowPic对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%93%E6%8D%B7OA/%E6%98%93%E6%8D%B7OA%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E8%BD%AF%E4%BB%B6ShowPic%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://www.secevery.com/toBugInfo?id=1821006769128906753
- https://www.ddpoc.com/DVB-2024-7799.html
- https://cn-sec.com/archives/3068791.html
- https://cn-sec.com/archives/3035371.html
- https://blog.csdn.net/u010025272/article/details/135430716
- https://github.com/eeeeeeeeee-code/POC
- https://gitea.com/Run0nceEx/POC
- https://vip.bdziyi.com/11496/
- http://www.wwlib.cn/index.php/artread/artid/13384.html
