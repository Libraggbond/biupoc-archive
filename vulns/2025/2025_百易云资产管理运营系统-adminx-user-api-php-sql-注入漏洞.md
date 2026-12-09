---
title: 百易云资产管理运营系统 /adminx/user.api.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: 百易
product: 百易云资产管理运营系统
published: '2025-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ssGVANAXdZEM5plRhiO6O00NLK5dcjEivsoR2y89zkFSLqSGzSSf4k05h5U0rnW8hCr8Z1J0CKCk8dpUmV845ZOXfD3ypPESxYsWVKsma0O5EmKLfKkvdJ6EidCTnA23vGo
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fufile.api.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/143035950
- https://www.cnblogs.com/LeouMaster/p/18509643
- https://cn-sec.com/archives/3271389.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fticket.edit.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/baiyishequ-wuser-admin-house-collect-sqli.html
- https://cn-sec.com/archives/3251741.html
- https://ddpoc.com/DVB-2024-8522.html
- https://mrxn.net/jswz/baiyishequ-adminx-feeStandard-Apply-save2-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fadmin.ticket.close.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 百易云资产管理运营系统 /adminx/user.api.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ssGVANAXdZEM5plRhiO6O00NLK5dcjEivsoR2y89zkFSLqSGzSSf4k05h5U0rnW8hCr8Z1J0CKCk8dpUmV845ZOXfD3ypPESxYsWVKsma0O5EmKLfKkvdJ6EidCTnA23vGo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：百易云资产管理运营系统
- **收录日期**：2025-07-09
- **PoC 状态**：Not yet public

## 描述

百易云资产管理运营系统是一款专为资产管理和运营设计的软件，提供高效的资产管理解决方案。系统在接口imaRead.make.php和leaseImaRead.make.php中，未对用户输入的project_id参数进行过滤，导致SQL注入漏洞。攻击者可以利用此漏洞获取数据库中的敏感信息（如管理员密码、用户数据），甚至通过高权限写入木马，进一步控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fufile.api.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/143035950
- https://www.cnblogs.com/LeouMaster/p/18509643
- https://cn-sec.com/archives/3271389.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%B5%84%E7%AE%A1%E4%BA%91/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E8%BF%90%E8%90%A5%E7%B3%BB%E7%BB%9Fticket.edit.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/baiyishequ-wuser-admin-house-collect-sqli.html
- https://cn-sec.com/archives/3251741.html
- https://ddpoc.com/DVB-2024-8522.html
- https://mrxn.net/jswz/baiyishequ-adminx-feeStandard-Apply-save2-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E7%99%BE%E6%98%93%E4%BA%91%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fadmin.ticket.close.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
