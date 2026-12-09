---
title: 新开普智慧校园系统invoke.action远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 新开普智慧校园系统
published: '2024-08-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kiBtyIF1rG4DgOKp8PC5VF-aibhL7mSPw49NpO4g1aHY8n3dR9NZF22zYlKnKhc7gYQ3h-AeYi8umk00Tt-ccV9cDSTDbzjoYk-_r5cJe5QhTW2fVCeiQ7URpw
references:
- https://github.com/zh-byte/rce
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%96%B0%E5%BC%80%E6%99%AE%E6%99%BA%E6%85%A7%E6%A0%A1%E5%9B%AD%E7%B3%BB%E7%BB%9F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- http://sechub.in/view/2768633
- https://github.com/adminlove520/vulnerability/blob/main/X10-1%E6%96%B0%E5%BC%80%E6%99%AE-%E6%99%BA%E6%85%A7%E6%A0%A1%E5%9B%AD%E7%B3%BB%E7%BB%9F-RCE.pdf
- https://github.com/emadshanab/goby-POC3/blob/master/2023HW/2023.8.15/%E6%96%B0%E5%BC%80%E6%99%AE%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://jiwo.org/ken/detail.php?id=3329
- https://cn-sec.com/archives/2247137.html
- https://blog.csdn.net/m0_46317063/article/details/132303688
- https://cn-sec.com/archives/2254476.html
- https://blog.csdn.net/wph110016/article/details/143105054
- https://github.com/admin772/POC/blob/main/%E6%96%B0%E5%BC%80%E6%99%AE%E6%8E%8C%E4%B8%8A%E6%A0%A1%E5%9B%AD%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E6%96%B0%E5%BC%80%E6%99%AE%E6%8E%8C%E4%B8%8A%E6%A0%A1%E5%9B%AD%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C.md
- https://github.com/luck-ying/Library-POC/blob/master/2023HW/2023.8.15/%E6%96%B0%E5%BC%80%E6%99%AE%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%96%B0%E5%BC%80%E6%99%AE-%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-service.action-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- http://sechub.in/view/2769878
- https://blog.csdn.net/weixin_48539059/article/details/134263970
---

# 新开普智慧校园系统invoke.action远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kiBtyIF1rG4DgOKp8PC5VF-aibhL7mSPw49NpO4g1aHY8n3dR9NZF22zYlKnKhc7gYQ3h-AeYi8umk00Tt-ccV9cDSTDbzjoYk-_r5cJe5QhTW2fVCeiQ7URpw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：新开普智慧校园系统
- **收录日期**：2024-08-13
- **PoC 状态**：Not yet public

## 描述

新开普智慧校园体系基于业务、数据双中台理念，建立共享开放能力平台，实现能力开放和服务与数据的全生命周期治理；基于一云多端，混合云服务模式，覆盖管理、生活、教学、科研和社会化服务全场景，让师生随时随地获得资源和服务；围绕按主题建设，按场景上线，以评促建，可持续发展的路径，渐进建设全业务应用场景，让智慧校园建设更简单。攻击者可在未经身份认证的情况下，可调用后台接口，构造恶意代码实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zh-byte/rce
- https://github.com/ibaiw/2023Hvv/blob/main/%E6%96%B0%E5%BC%80%E6%99%AE%E6%99%BA%E6%85%A7%E6%A0%A1%E5%9B%AD%E7%B3%BB%E7%BB%9F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- http://sechub.in/view/2768633
- https://github.com/adminlove520/vulnerability/blob/main/X10-1%E6%96%B0%E5%BC%80%E6%99%AE-%E6%99%BA%E6%85%A7%E6%A0%A1%E5%9B%AD%E7%B3%BB%E7%BB%9F-RCE.pdf
- https://github.com/emadshanab/goby-POC3/blob/master/2023HW/2023.8.15/%E6%96%B0%E5%BC%80%E6%99%AE%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://jiwo.org/ken/detail.php?id=3329
- https://cn-sec.com/archives/2247137.html
- https://blog.csdn.net/m0_46317063/article/details/132303688
- https://cn-sec.com/archives/2254476.html
- https://blog.csdn.net/wph110016/article/details/143105054
- https://github.com/admin772/POC/blob/main/%E6%96%B0%E5%BC%80%E6%99%AE%E6%8E%8C%E4%B8%8A%E6%A0%A1%E5%9B%AD%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E6%96%B0%E5%BC%80%E6%99%AE%E6%8E%8C%E4%B8%8A%E6%A0%A1%E5%9B%AD%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C.md
- https://github.com/luck-ying/Library-POC/blob/master/2023HW/2023.8.15/%E6%96%B0%E5%BC%80%E6%99%AE%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%96%B0%E5%BC%80%E6%99%AE-%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-service.action-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- http://sechub.in/view/2769878
- https://blog.csdn.net/weixin_48539059/article/details/134263970
