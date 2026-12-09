---
title: 百易云资产管理运营系统 save 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 百易
product: 百易云资产管理系统
published: '2025-05-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4jjs4Cgx_XGWK-YYbu6vrAJVaDI3Seg_VZYIlJn5SJhpNFbMkWiInaXHEkNelZuDH_Udi4CQPUR4BRvaan-9mePmVDtlw12LZ7trd0MW_0bA73b8JTUX
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fticket.edit.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3193702.html
- https://ddpoc.com/DVB-2024-8538.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fufile.api.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18509643
- https://mrxn.net/jswz/baiyishequ-wuser-admin-house-collect-sqli.html
- https://mrxn.net/jswz/baiyishequ-adminx-feeStandard-Apply-save2-sqli.html
- https://ddpoc.com/DVB-2025-8882.html
- https://cn-sec.com/archives/3271389.html
- https://cn-sec.com/archives/3229392.html
- https://www.ddpoc.com/DVB-2025-9122.html
---

# 百易云资产管理运营系统 save 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4jjs4Cgx_XGWK-YYbu6vrAJVaDI3Seg_VZYIlJn5SJhpNFbMkWiInaXHEkNelZuDH_Udi4CQPUR4BRvaan-9mePmVDtlw12LZ7trd0MW_0bA73b8JTUX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：百易云资产管理系统
- **收录日期**：2025-05-27
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fticket.edit.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3193702.html
- https://ddpoc.com/DVB-2024-8538.html
- https://github.com/adysec/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fufile.api.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/LeouMaster/p/18509643
- https://mrxn.net/jswz/baiyishequ-wuser-admin-house-collect-sqli.html
- https://mrxn.net/jswz/baiyishequ-adminx-feeStandard-Apply-save2-sqli.html
- https://ddpoc.com/DVB-2025-8882.html
- https://cn-sec.com/archives/3271389.html
- https://cn-sec.com/archives/3229392.html
- https://www.ddpoc.com/DVB-2025-9122.html
