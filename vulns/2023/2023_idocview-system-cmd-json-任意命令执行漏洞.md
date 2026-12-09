---
title: IDocView /system/cmd.json 任意命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: IDocView
published: '2023-12-07 19:03:32'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZgK1z0BwJGrSTEPDLsQKxUtYYK0HVOBZ8A_IIRPiBsvnwHVjWTUlYgL16RjtNbwnKvwilFEEKJRpX_l-Hiwb6uq7H7zO3cfCqnkqOVY
references:
- https://developer.baidu.com/article/details/2857269
- https://juejin.cn/post/7317854227748290560
- https://github.com/adysec/POC/blob/main/wpoc/iDocView/I%20Doc%20View%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiayu729100940/article/details/135068973
- https://www.wangsu.com/news/content/blog/3618
- https://stack.chaitin.com/tool/detail/1257
- https://blog.csdn.net/WangsuSecurity/article/details/135114954
- https://cloud.tencent.com/developer/article/2376094
- https://www.secrss.com/articles/60990
- https://github.com/anfugui/11111/blob/main/iDocView%20upload%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://dev.to/sharon_42e16b8da44dabde6d/idocview-rce-vulnerability-how-a-simple-url-leads-to-remote-code-execution-1ccc
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
---

# IDocView /system/cmd.json 任意命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZgK1z0BwJGrSTEPDLsQKxUtYYK0HVOBZ8A_IIRPiBsvnwHVjWTUlYgL16RjtNbwnKvwilFEEKJRpX_l-Hiwb6uq7H7zO3cfCqnkqOVY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：IDocView
- **收录日期**：2023-12-07 19:03:32
- **PoC 状态**：Not yet public

## 描述

IDocView在/system/cmd.json存在任意命令执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://developer.baidu.com/article/details/2857269
- https://juejin.cn/post/7317854227748290560
- https://github.com/adysec/POC/blob/main/wpoc/iDocView/I%20Doc%20View%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiayu729100940/article/details/135068973
- https://www.wangsu.com/news/content/blog/3618
- https://stack.chaitin.com/tool/detail/1257
- https://blog.csdn.net/WangsuSecurity/article/details/135114954
- https://cloud.tencent.com/developer/article/2376094
- https://www.secrss.com/articles/60990
- https://github.com/anfugui/11111/blob/main/iDocView%20upload%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://dev.to/sharon_42e16b8da44dabde6d/idocview-rce-vulnerability-how-a-simple-url-leads-to-remote-code-execution-1ccc
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
