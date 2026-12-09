---
title: 用友 U8 Cloud ResetPwd.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U71K_EJoIicGljS6QjDiw7DUMqQwxrz4WiaS0jUDe8p9BjQeiZkbS6qKNog7ecGmolPLFC4hUOU8eSOVMFQqaDocWHqm
references:
- https://stack.chaitin.com/poc/detail/4900
- https://cn-sec.com/archives/2210481.html
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://www.ihonker.com/thread-32826-1-1.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://cloud.tencent.com/developer/article/2416087
---

# 用友 U8 Cloud ResetPwd.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U71K_EJoIicGljS6QjDiw7DUMqQwxrz4WiaS0jUDe8p9BjQeiZkbS6qKNog7ecGmolPLFC4hUOU8eSOVMFQqaDocWHqm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-03-27
- **PoC 状态**：Not yet public

## 描述

用友U8cloudv1.0-v5.0版本ResetPwd.jsp存在SQL注入漏洞，攻击者未经授权可以访问数据库中的数据，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/poc/detail/4900
- https://cn-sec.com/archives/2210481.html
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://www.ihonker.com/thread-32826-1-1.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://cloud.tencent.com/developer/article/2416087
