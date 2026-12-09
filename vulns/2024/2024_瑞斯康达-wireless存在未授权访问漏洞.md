---
title: 瑞斯康达 wireless存在未授权访问漏洞
cve: ''
severity: 低危
type: 认证绕过/未认证
vendor: ''
product: 瑞斯康达wireless
published: '2024-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4rMzkBxlD3hbK8N-r-_aq6dXigmaREvaiXqzMq-B0g-xu3bBKCI27u_jFlBTnnq2X9FoiJ3Z8jr33pu4-PFSbye8IcVs7OT9nO6A
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BEmain.asp%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8582.html
- https://cn-sec.com/archives/3325095.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE%E5%A4%9A%E4%B8%9A%E5%8A%A1%E6%99%BA%E8%83%BD%E7%BD%91%E5%85%B3list_service_manage.php%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE
---

# 瑞斯康达 wireless存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4rMzkBxlD3hbK8N-r-_aq6dXigmaREvaiXqzMq-B0g-xu3bBKCI27u_jFlBTnnq2X9FoiJ3Z8jr33pu4-PFSbye8IcVs7OT9nO6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：瑞斯康达wireless
- **收录日期**：2024-12-12
- **PoC 状态**：Not yet public

## 描述

瑞斯康达多业务智能网关，作为网络间的连接器或协议转换器，能够在多个网络间提供数据转换服务。瑞斯康达wireless存在未授权访问漏洞，攻击者可以直接访问后台页面获取大量敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BEmain.asp%E6%9C%AA%E6%8E%88%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8582.html
- https://cn-sec.com/archives/3325095.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE%E5%A4%9A%E4%B8%9A%E5%8A%A1%E6%99%BA%E8%83%BD%E7%BD%91%E5%85%B3list_service_manage.php%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE
