---
title: 九思OA SAVEFILE 接口存在文件上传覆盖漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 九思
product: 九思OA
published: '2025-06-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DibspDXYF57hGBA3llcDPkLnF5qVqU79Irfxa1qKqZ99Q51_qv8SYZdryq8D6NT27Kuh2pB4229r5Xh7v5aDgutfpu7BokNcq34rHUJxkquz
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E7%B3%BB%E7%BB%9Fupload_l.jsp%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/szjr123/JiusiOAExploitTool
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3WebServiceProxy%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3dl.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 九思OA SAVEFILE 接口存在文件上传覆盖漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DibspDXYF57hGBA3llcDPkLnF5qVqU79Irfxa1qKqZ99Q51_qv8SYZdryq8D6NT27Kuh2pB4229r5Xh7v5aDgutfpu7BokNcq34rHUJxkquz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：九思OA
- **收录日期**：2025-06-03
- **PoC 状态**：Not yet public

## 描述

九思OA 存在文件上传覆盖漏洞，攻击者可利用此漏洞上传文件接管服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E7%B3%BB%E7%BB%9Fupload_l.jsp%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/szjr123/JiusiOAExploitTool
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3WebServiceProxy%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3dl.jsp%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
