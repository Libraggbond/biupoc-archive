---
title: 数字认证-电子签章系统 /msgTemplate/content/notice 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 数字认证电子签章系统
published: '2024-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y1LJF-trPnhZ5UqAYbo_qvM0X4KcptiSZVEGJvYpIEnuOXPBQp3-hwg6dxKhG_VduStr9ENKAM2clrjNW7pY_1V5wPpaZSP7zmNGBQAIXvju0QJT7_i2OKWXwYZNYBPXYCVVS3k4Ha8sSblfbuN-
references:
- https://www.secrss.com/articles/79737
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E7%B3%BB%E7%BB%9F/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E5%B9%B3%E5%8F%B0ukeysign%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/1eceadb5-c17a-4d5e-a958-7496dbcf9d72
- https://www.szai.edu.cn/xxhglzx/info/1172/3416.htm
- https://avd.aliyun.com/detail?id=AVD-2023-1678755
- https://www.ctfiot.com/254931.html
- https://www.oscs1024.com/hd/MPS-79hi-x3ce
- https://www.xtcaq.com/nd.jsp?id=9129
- https://blog.csdn.net/murphysec/article/details/149319661
- https://www.51uos.com/news/industry/9684.html
- https://www.seaarea.com/news/newsinfo_37416
- https://www.secevery.com/toBugInfo?id=1817841960262737921
---

# 数字认证-电子签章系统 /msgTemplate/content/notice 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y1LJF-trPnhZ5UqAYbo_qvM0X4KcptiSZVEGJvYpIEnuOXPBQp3-hwg6dxKhG_VduStr9ENKAM2clrjNW7pY_1V5wPpaZSP7zmNGBQAIXvju0QJT7_i2OKWXwYZNYBPXYCVVS3k4Ha8sSblfbuN-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：数字认证电子签章系统
- **收录日期**：2024-07-30
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/79737
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E7%B3%BB%E7%BB%9F/%E5%A5%91%E7%BA%A6%E9%94%81%E7%94%B5%E5%AD%90%E7%AD%BE%E7%AB%A0%E5%B9%B3%E5%8F%B0ukeysign%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail/1eceadb5-c17a-4d5e-a958-7496dbcf9d72
- https://www.szai.edu.cn/xxhglzx/info/1172/3416.htm
- https://avd.aliyun.com/detail?id=AVD-2023-1678755
- https://www.ctfiot.com/254931.html
- https://www.oscs1024.com/hd/MPS-79hi-x3ce
- https://www.xtcaq.com/nd.jsp?id=9129
- https://blog.csdn.net/murphysec/article/details/149319661
- https://www.51uos.com/news/industry/9684.html
- https://www.seaarea.com/news/newsinfo_37416
- https://www.secevery.com/toBugInfo?id=1817841960262737921
