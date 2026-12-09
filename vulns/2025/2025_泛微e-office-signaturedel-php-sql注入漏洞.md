---
title: 泛微E-Office SignatureDel.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微EOffice
published: '2025-05-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4IXOTns07hTccjWI-PkeuL3XSroGyr2fUXiUzpKqlPZd-YHJpZlJQbu8fDHxSYEIPSO_nnDiWFgczxM8YRl_MnKvh4ipx14c1UQ
references:
- https://mrxn.net/jswz/eoffice-iWebOffice-Signature-SignatureDel-SignatureID-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office%E7%B3%BB%E7%BB%9Fsms_page.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17778897.html
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
- http://www.aqtd.com/nd.jsp?fromColId=-1&id=6700&_ngc=-1
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-office-10%E6%8E%A5%E5%8F%A3leave_record.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Office%20group_xml.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://mrxn.net/jswz/eoffice-webservice-json-list-wsdl-sqli.html
- https://cloud.tencent.com/developer/article/2651910
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 泛微E-Office SignatureDel.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4IXOTns07hTccjWI-PkeuL3XSroGyr2fUXiUzpKqlPZd-YHJpZlJQbu8fDHxSYEIPSO_nnDiWFgczxM8YRl_MnKvh4ipx14c1UQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微EOffice
- **收录日期**：2025-05-20
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/eoffice-iWebOffice-Signature-SignatureDel-SignatureID-sqli.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-office%E7%B3%BB%E7%BB%9Fsms_page.php%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17778897.html
- https://stack.chaitin.com/vuldb/detail/9d4baa45-9e55-418f-b68f-bb10a9634999
- http://www.aqtd.com/nd.jsp?fromColId=-1&id=6700&_ngc=-1
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-office-10%E6%8E%A5%E5%8F%A3leave_record.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEOA%20E-Office%20group_xml.php%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://mrxn.net/jswz/eoffice-webservice-json-list-wsdl-sqli.html
- https://cloud.tencent.com/developer/article/2651910
- https://github.com/Mr-xn/Penetration_Testing_POC
