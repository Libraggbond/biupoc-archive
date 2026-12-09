---
title: 用友NC UploadServlet 接口存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2023-02-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2nByNvHHY4jETjwitSq4bJYXD7iWk-2K7hcc6EuJzpjp89D82DVj-u_pjB8xhOUOPyndYJPTJnwyQhPekyfT7DtDep6CNSCsC45q4Ds5tAM
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-FileReceiveServlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/archive/2023/10/28
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3ConfigResourceServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail?id=591a76df-7c85-4ed7-8f63-5be7548b3bb3
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://www.ufida168.com/case_detail/3199.html
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://bbs.kanxue.com/thread-278455.htm
- https://cn-sec.com/archives/3885822.html
- https://cangqingzhe.github.io/2021/10/23/%E7%94%A8%E5%8F%8BNC6-5%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://github.com/j2ekim/YonyouNC_Tip
- https://blog.csdn.net/qq_39573664/article/details/135216549
- https://github.com/emadshanab/goby-poc/blob/main/Yonyou-NC-BaseApp-UploadServlet-Deserialization-RCE.json
- https://s4e.io/tools/yonyou-nc-baseapp-deserialization-of-untrusted-data
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://hackeyes.github.io/2021/04/16/%E7%94%A8%E5%8F%8BNC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
---

# 用友NC UploadServlet 接口存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2nByNvHHY4jETjwitSq4bJYXD7iWk-2K7hcc6EuJzpjp89D82DVj-u_pjB8xhOUOPyndYJPTJnwyQhPekyfT7DtDep6CNSCsC45q4Ds5tAM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2023-02-02
- **PoC 状态**：Not yet public

## 描述

用友NC nc.document.pub.fileSystem.servlet.UploadServlet反序列化

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-FileReceiveServlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/archive/2023/10/28
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3ConfigResourceServlet%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail?id=591a76df-7c85-4ed7-8f63-5be7548b3bb3
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://www.ufida168.com/case_detail/3199.html
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://bbs.kanxue.com/thread-278455.htm
- https://cn-sec.com/archives/3885822.html
- https://cangqingzhe.github.io/2021/10/23/%E7%94%A8%E5%8F%8BNC6-5%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/
- https://github.com/j2ekim/YonyouNC_Tip
- https://blog.csdn.net/qq_39573664/article/details/135216549
- https://github.com/emadshanab/goby-poc/blob/main/Yonyou-NC-BaseApp-UploadServlet-Deserialization-RCE.json
- https://s4e.io/tools/yonyou-nc-baseapp-deserialization-of-untrusted-data
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://hackeyes.github.io/2021/04/16/%E7%94%A8%E5%8F%8BNC%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
